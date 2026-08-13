# UPI Transaction Analysis using Python & SQL

## Project Overview

This beginner-friendly project analyzes **synthetic UPI transaction data** using Python and SQL.

The goal is to understand transaction trends, transaction value, payment categories, bank performance, and transaction failures.

## Skills Demonstrated

- Python
- SQL
- SQLite
- Pandas
- Matplotlib
- Data Cleaning
- Exploratory Data Analysis
- Business Analytics

## Business Questions

This project answers:

1. How many transactions were made?
2. What is the total transaction value?
3. What is the average transaction value?
4. What is the transaction success rate?
5. How do transactions change month by month?
6. Which category has the highest transaction value?
7. Which bank has the highest failure rate?
8. What are the most common transaction failure reasons?
9. Which city generates the highest transaction value?
10. Which payment method is used most frequently?

## Dataset

The project contains **5,000 synthetic transactions** from January to June 2025.

Columns:

- transaction_id
- customer_id
- transaction_date
- amount
- category
- bank
- city
- payment_method
- status
- failure_reason

**Note:** The dataset is synthetic and is not PhonePe proprietary data.

## Project Workflow

```text
CSV Dataset
     ↓
Python / Pandas
     ↓
Data Cleaning
     ↓
SQLite Database
     ↓
SQL Queries
     ↓
Business Analysis
     ↓
Matplotlib Visualizations
```

## How to Run

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the project

```bash
python src/analysis.py
```

The program creates:

- SQLite database
- CSV analysis reports
- PNG charts

## Folder Structure

```text
UPI-Transaction-Analysis/
│
├── data/
│   └── upi_transactions.csv
│
├── sql/
│   ├── schema.sql
│   └── queries.sql
│
├── src/
│   └── analysis.py
│
├── outputs/
│   ├── kpis.csv
│   ├── monthly_analysis.csv
│   ├── category_analysis.csv
│   ├── bank_failure_analysis.csv
│   ├── failure_reason_analysis.csv
│   ├── city_analysis.csv
│   ├── payment_method_analysis.csv
│   └── charts
│
├── requirements.txt
└── README.md
```

## Future Improvements

- Add Power BI dashboard
- Add customer segmentation
- Add regression for transaction failure prediction
- Add transaction forecasting
