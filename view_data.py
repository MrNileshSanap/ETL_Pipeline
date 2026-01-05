import sqlite3
import pandas as pd

conn = sqlite3.connect('data/warehouse_sales.db')
df = pd.read_sql_query('SELECT * FROM warehouse_sales LIMIT 10', conn)
print(df.to_string(index=False))
conn.close()
