# Electronic Retail Company Sales Data Warehouse

A mini data-warehouse project designed for analytics on electronic retail sales.  
This project models sales data using **Fact & Dimension tables**, and demonstrates **OLAP operations** such as **GROUPING SETS**, **ROLLUP**, **CUBE**, and **MATERIALIZED VIEWS**.

---

## Project Structure

```
electronic_retail_company_sales_data_warehouse/
│
├── data/
│ └── electronics.db # SQLite database (auto-created if not exists)
│
├── sql/
│ ├── create_tables.py # Python script to create all DW tables
│ ├── grouping_sets.sql # Query using GROUPING SETS
│ ├── rollup.sql # Query using ROLLUP
│ ├── cube.sql # Query using CUBE
│ └── materialized_view.sql # Materialized view example (PostgreSQL/Oracle)
│
└── README.md # Project documentation
```

---

## Data Warehouse Schema

### **Fact Table**
**FactSales**
- Salesid (PK)  
- Dateid (FK)  
- Productid (FK)  
- Segmentid (FK)  
- Price_PerUnit  
- QuantitySold  

### **Dimension Tables**
**DimDate**
- Dateid  
- date  
- Year  
- Quarter  
- QuarterName  
- Month  
- Monthname  
- Day  
- Weekday  
- WeekdayName  

**DimProduct**
- Productid  
- Producttype  

**DimCustomerSegment**
- Segmentid  
- City  

This structure follows a **Star Schema**.

---

## Getting Started

### **1. Create the tables**

Run the following Python script located in the `sql/` folder:

```bash
python sql/create_tables.py
```