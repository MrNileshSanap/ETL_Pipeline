import pandas as pd
import logging

def clean_data(df):
    logging.info("Cleaning data")
    # Drop rows with all NaN values
    df = df.dropna(how='all')
    # Fill NaN in numeric columns with 0, others with empty string
    for col in df.columns:
        if df[col].dtype in ['int64', 'float64']:
            df[col] = df[col].fillna(0)
        else:
            df[col] = df[col].fillna('')
    # Convert Date column if exists
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    logging.info(f"Data cleaned: {len(df)} rows remaining")
    return df
