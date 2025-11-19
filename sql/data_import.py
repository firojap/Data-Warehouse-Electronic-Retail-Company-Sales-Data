import sqlite3
import pandas as pd

# Connect to the SQLite database
conn = sqlite3.connect("electronics.db")

# Read the CSV files
df_dim_date = pd.read_csv(r"C:\Users\firoj\OneDrive\Desktop\IBM_DE\Electronic_retail_company_DW\data\DimDate.csv")
df_dim_product = pd.read_csv(r"C:\Users\firoj\OneDrive\Desktop\IBM_DE\Electronic_retail_company_DW\data\DimProduct.csv")
df_dim_customer = pd.read_csv(r"C:\Users\firoj\OneDrive\Desktop\IBM_DE\Electronic_retail_company_DW\data\DimCustomerSegment.csv")
df_fact_sales = pd.read_csv(r"C:\Users\firoj\OneDrive\Desktop\IBM_DE\Electronic_retail_company_DW\data\FactSales.csv")

# print(df.columns)

# Write data into DimDate table
df_dim_date.to_sql("DimDate", conn, if_exists="append", index=False)
df_dim_product.to_sql("DimProduct", conn, if_exists="append", index=False)
df_dim_customer.to_sql("DimCustomerSegment", conn, if_exists="append", index=False)
df_fact_sales.to_sql("FactSales", conn, if_exists="append", index=False)

conn.close()

print("Data loaded into different tables successfully!")
