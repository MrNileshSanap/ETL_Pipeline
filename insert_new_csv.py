import sys
import os
sys.path.append(os.path.dirname(__file__))

import pandas as pd
import sqlite3
from etl.transform import clean_data

def insert_new_csv(csv_path, db_path='data/warehouse_sales.db', table_name='warehouse_sales'):
    """
    Load a new CSV file, clean it, and insert into the SQLite database.
    """
    # Load the CSV
    df = pd.read_csv(csv_path)
    print(f"Loaded {len(df)} rows from {csv_path}")

    # Clean the data
    df_clean = clean_data(df)
    print(f"Cleaned data: {len(df_clean)} rows")

    # Connect to SQLite and insert
    conn = sqlite3.connect(db_path)
    df_clean.to_sql(table_name, conn, if_exists='append', index=False)
    conn.close()
    print(f"Inserted {len(df_clean)} rows into {table_name}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python insert_new_csv.py <path_to_csv>")
        sys.exit(1)
    csv_path = sys.argv[1]
    insert_new_csv(csv_path)
