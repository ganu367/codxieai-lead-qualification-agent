import uuid
import io
import pandas as pd
from fastapi import FastAPI, UploadFile, File, HTTPException, BackgroundTasks
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field
from typing import Literal

from langgraph.types import Command

from app.graph.workflow import build_workflow
from app.schemas.lead import LeadInput
from app.schemas.analysis import ReviewRequest
from app.api.store import jobs, lead_runs

from app.agents.job import (create_initial_state,)
from app.utils.common import (normalize_record,)

app = FastAPI(
    title="AI Lead Qualification Agent",
    description="AI-powered lead qualification using LangGraph and Gemini",
    version="1.0.0"
)

workflow = build_workflow()


def process_job(job_id, records):

    job = jobs[job_id]

    job["status"] = "processing"

    for index, record in enumerate(records, start=1):

        try:

            normalized = normalize_record(record)

            lead = LeadInput.model_validate(normalized)

            initial_state = create_initial_state(lead)

            thread_id = f"{job_id}-{lead.lead_id}"

            config = {
                "configurable": {
                    "thread_id": thread_id
                }
            }

            print(f"Processing lead: {lead.lead_id}")

            result = workflow.invoke(
                initial_state,
                config=config
            )

            lead_id = lead.lead_id

            lead_runs[(job_id, lead_id)] = config

            if result.get("__interrupt__"):

                job["pending_review"].append({
                    "lead_id": lead_id,
                    "company": lead.company,
                    "thread_id": thread_id,
                    "score": result.get("final_score"),
                    "status": "pending_review"
                })

            else:

                job["results"].append(result)

            job["processed"] += 1

        except Exception as exc:

            job["failed"] += 1

            job["errors"].append({
                "row": index,
                "error": str(exc)
            })

    if job["pending_review"]:
        job["status"] = "awaiting_review"
    else:
        job["status"] = "completed"



@app.post("/api/leads/upload")
async def upload_leads(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...)
):

    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are supported"
        )

    content = await file.read()

    if len(content) > 5 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="Maximum upload size is 5 MB"
        )

    try:

        df = pd.read_csv(io.BytesIO(content))

    except Exception as exc:

        raise HTTPException(
            status_code=400,
            detail=f"Unable to read CSV: {exc}"
        )

    if df.empty:
        raise HTTPException(
            status_code=400,
            detail="CSV file is empty"
        )

    records = df.to_dict(orient="records")

    # Validate the entire CSV before starting the job.
    validated_records = []
    validation_errors = []

    for index, record in enumerate(records, start=2):

        try:

            lead = LeadInput.model_validate(
                normalize_record(record)
            )

            validated_records.append(
                lead.model_dump(mode="json")
            )

        except Exception as exc:

            validation_errors.append({
                "row": index,
                "error": str(exc)
            })

    if validation_errors:

        raise HTTPException(
            status_code=422,
            detail={
                "message": "CSV validation failed",
                "errors": validation_errors
            }
        )

    lead_ids = [
        record["lead_id"]
        for record in validated_records
    ]

    if len(lead_ids) != len(set(lead_ids)):
        raise HTTPException(
            status_code=422,
            detail="Duplicate lead_id values found"
        )

    job_id = str(uuid.uuid4())

    jobs[job_id] = {
        "job_id": job_id,
        "status": "queued",
        "total": len(validated_records),
        "processed": 0,
        "failed": 0,
        "pending_review": [],
        "results": [],
        "errors": []
    }

    background_tasks.add_task(
        process_job,
        job_id,
        validated_records
    )

    return {
        "message": "CSV uploaded successfully",
        "job_id": job_id,
        "total_leads": len(validated_records),
        "status": "queued"
    }




@app.get("/api/jobs/{job_id}")
def get_job_status(job_id: str):

    job = jobs.get(job_id)

    if not job:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    return {
        "job_id": job_id,
        "status": job["status"],
        "total": job["total"],
        "processed": job["processed"],
        "failed": job["failed"],
        "pending_review_count": len(job["pending_review"])
    }




@app.get("/api/jobs/{job_id}/pending-review")
def get_pending_reviews(job_id: str):

    job = jobs.get(job_id)

    if not job:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    return {
        "job_id": job_id,
        "pending_review": job["pending_review"]
    }




@app.post("/api/jobs/{job_id}/leads/{lead_id}/review")
def review_lead(
    job_id: str,
    lead_id: str,
    request: ReviewRequest
):

    job = jobs.get(job_id)

    if not job:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    pending = next(
        (
            item for item in job["pending_review"]
            if item["lead_id"] == lead_id
        ),
        None
    )

    if not pending:
        raise HTTPException(
            status_code=404,
            detail="Lead is not awaiting review"
        )

    config = lead_runs.get((job_id, lead_id))

    if not config:
        raise HTTPException(
            status_code=404,
            detail="Workflow checkpoint not found"
        )

    decision = request.model_dump()

    result = workflow.invoke(
        Command(resume=decision),
        config=config
    )

    if result.get("__interrupt__"):
        raise HTTPException(
            status_code=409,
            detail="Workflow requires another review action"
        )

    job["pending_review"].remove(pending)

    job["results"].append(result)

    if job["processed"] == job["total"] and not job["pending_review"]:
        job["status"] = "completed"

    return {
        "message": "Human review submitted",
        "lead_id": lead_id,
        "decision": request.action,
        "status": result.get("status"),
        "export_ready": result.get("export_ready", False)
    }




@app.get("/api/jobs/{job_id}/results")
def get_job_results(job_id: str):

    job = jobs.get(job_id)

    if not job:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    return {
        "job_id": job_id,
        "results": [
            {
                "lead_id": result["lead"]["lead_id"],
                "company": result["lead"]["company"],
                "score": result.get("final_score"),
                "status": result.get("status"),
                "exported": bool(result.get("exported_record"))
            }
            for result in job["results"]
        ],
        "errors": job["errors"]
    }



@app.get("/api/jobs/{job_id}/export")
def export_results(job_id: str):

    job = jobs.get(job_id)

    if not job:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    approved_records = [
        result["exported_record"]
        for result in job["results"]
        if result.get("status") == "approved"
        and result.get("export_ready") is True
        and result.get("exported_record")
    ]

    if not approved_records:
        raise HTTPException(
            status_code=404,
            detail="No approved leads available for export"
        )

    df = pd.DataFrame(approved_records)

    output = io.StringIO()

    df.to_csv(output, index=False)

    output.seek(0)

    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={
            "Content-Disposition":
                f"attachment; filename=approved-leads-{job_id}.csv"
        }
    )


@app.get("/")
def root():

    return {
        "message": "AI Lead Qualification Agent ",
        "docs": "/docs"
    }