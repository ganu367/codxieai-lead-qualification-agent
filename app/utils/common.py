import pandas as pd

def normalize_record(record):

    return {
        key: None if pd.isna(value) else value
        for key, value in record.items()
    }
    

    