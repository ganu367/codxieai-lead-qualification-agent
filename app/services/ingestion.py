import pandas as pd

from app.schemas.lead import LeadInput


class LeadIngestionService:

    def __init__(self, file_path: str):
        self.file_path = file_path

    def load_leads(self) -> list[LeadInput]:

        df = pd.read_csv(self.file_path)

        records = df.to_dict(orient="records")

        leads = []

        for record in records:
            record = {
                key: (
                    None if pd.isna(value) else value
                )
                for key, value in record.items()
            }
            try:
                lead = LeadInput(**record)
                leads.append(lead)

            except Exception as error:
                print(
                    f"Invalid lead: "
                    f"{record.get('lead_id')} - {error}"
                )

        return leads