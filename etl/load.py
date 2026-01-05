import pandas as pd
import sqlite3
import logging

def load_to_sqlite(df, config):
    """
    Loads a Pandas DataFrame into a SQLite database.
    """
    db_path = config['sqlite']['db_path']
    table_name = config['sqlite']['table']

    logging.info(f"Loading data to {table_name} in SQLite database at {db_path}")

    try:
        # Connect to SQLite (creates the file if it doesn't exist)
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Dynamically build CREATE TABLE statement with appropriate types
        create_cols = []
        for col in df.columns:
            if df[col].dtype in ['int64', 'float64']:
                create_cols.append(f'"{col}" REAL')
            else:
                create_cols.append(f'"{col}" TEXT')
        create_query = f'CREATE TABLE IF NOT EXISTS "{table_name}" ({", ".join(create_cols)});'
        cursor.execute(create_query)

        # Insert data
        df.to_sql(table_name, conn, if_exists='replace', index=False)

        # Commit and close
        conn.commit()
        cursor.close()
        conn.close()

        logging.info(f"Successfully loaded {len(df)} rows into {table_name} in {db_path}")

    except Exception as e:
        logging.exception("Failed to load data to SQLite")
        raise
