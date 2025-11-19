import sqlite3
import pandas as pd

conn = sqlite3.connect("electronics.db")

# Query
query = "SELECT * FROM DimDate";

df = pd.read_sql_query(query, conn)

print(df)

conn.close()
