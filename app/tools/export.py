import csv
from pathlib import Path


class LeadExportService:

    def __init__(self, output_file="data/approved_leads.csv"):
        self.output_file = Path(output_file)
        self.output_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self.fields = [
            "lead_id",
            "name",
            "company",
            "email",
            "category",
            "score",
            "priority",
            "reason",
            "reviewed_by",
            "review_comment"
        ]

    def export_lead(self, state):
        
        decision = state.get("human_decision") or {}
        
        if decision.get("action") != "approved":
            raise ValueError("Only human-approved leads can be exported")
        
    

        lead = state["lead"]
        score = state["final_score"]
        decision = state["human_decision"]

        record = {
            "lead_id": lead["lead_id"],
            "name": lead["name"],
            "company": lead["company"],
            "email": lead["email"],
            "category": score["category"],
            "score": score["score"],
            "priority": score["priority"],
            "reason": score["reason"],
            "reviewed_by": decision["reviewed_by"],
            "review_comment": decision["comment"]
        }

        file_exists = self.output_file.exists()

        with self.output_file.open(
            "a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=self.fields
            )

            if not file_exists or self.output_file.stat().st_size == 0:
                writer.writeheader()

            writer.writerow(record)

        return record