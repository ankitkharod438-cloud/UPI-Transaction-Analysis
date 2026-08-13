import sqlite3
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data" / "upi_transactions.csv"
DB = BASE / "upi_transactions.db"
OUTPUT = BASE / "outputs"

OUTPUT.mkdir(exist_ok=True)

# -----------------------------
# Load and clean data
# -----------------------------
df = pd.read_csv(DATA)

df["transaction_date"] = pd.to_datetime(df["transaction_date"])
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

df = df.drop_duplicates(subset=["transaction_id"])
df = df.dropna(subset=["amount", "category", "bank", "status"])

print("Dataset shape:", df.shape)
print("\nFirst 5 rows:")
print(df.head())

# -----------------------------
# Store data in SQLite
# -----------------------------
conn = sqlite3.connect(DB)

df.to_sql(
    "transactions",
    conn,
    if_exists="replace",
    index=False
)

# -----------------------------
# Run SQL queries
# -----------------------------

def run_query(sql, output_file):
    result = pd.read_sql_query(sql, conn)
    result.to_csv(OUTPUT / output_file, index=False)
    return result


kpis = run_query(
    '''
    SELECT
        COUNT(*) AS total_transactions,
        ROUND(SUM(amount), 2) AS total_transaction_value,
        ROUND(AVG(amount), 2) AS average_transaction_value,
        ROUND(
            100.0 * SUM(CASE WHEN status = 'SUCCESS' THEN 1 ELSE 0 END)
            / COUNT(*), 2
        ) AS success_rate
    FROM transactions;
    ''',
    "kpis.csv"
)

monthly = run_query(
    '''
    SELECT
        SUBSTR(transaction_date, 1, 7) AS month,
        COUNT(*) AS transaction_count,
        ROUND(SUM(amount), 2) AS transaction_value
    FROM transactions
    GROUP BY month
    ORDER BY month;
    ''',
    "monthly_analysis.csv"
)

category = run_query(
    '''
    SELECT
        category,
        COUNT(*) AS transaction_count,
        ROUND(SUM(amount), 2) AS transaction_value,
        ROUND(AVG(amount), 2) AS average_transaction_value
    FROM transactions
    GROUP BY category
    ORDER BY transaction_value DESC;
    ''',
    "category_analysis.csv"
)

bank = run_query(
    '''
    SELECT
        bank,
        COUNT(*) AS total_transactions,
        SUM(CASE WHEN status = 'FAILED' THEN 1 ELSE 0 END) AS failed_transactions,
        ROUND(
            100.0 * SUM(CASE WHEN status = 'FAILED' THEN 1 ELSE 0 END)
            / COUNT(*), 2
        ) AS failure_rate
    FROM transactions
    GROUP BY bank
    ORDER BY failure_rate DESC;
    ''',
    "bank_failure_analysis.csv"
)

failure = run_query(
    '''
    SELECT
        failure_reason,
        COUNT(*) AS failures
    FROM transactions
    WHERE status = 'FAILED'
    GROUP BY failure_reason
    ORDER BY failures DESC;
    ''',
    "failure_reason_analysis.csv"
)

city = run_query(
    '''
    SELECT
        city,
        COUNT(*) AS transaction_count,
        ROUND(SUM(amount), 2) AS transaction_value
    FROM transactions
    GROUP BY city
    ORDER BY transaction_value DESC;
    ''',
    "city_analysis.csv"
)

method = run_query(
    '''
    SELECT
        payment_method,
        COUNT(*) AS transaction_count,
        ROUND(AVG(amount), 2) AS average_transaction_value
    FROM transactions
    GROUP BY payment_method
    ORDER BY transaction_count DESC;
    ''',
    "payment_method_analysis.csv"
)

# -----------------------------
# Python visualizations
# -----------------------------

# Monthly transaction value
plt.figure(figsize=(9, 5))
plt.plot(
    monthly["month"],
    monthly["transaction_value"],
    marker="o"
)
plt.title("Monthly Transaction Value")
plt.xlabel("Month")
plt.ylabel("Transaction Value")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT / "monthly_transaction_value.png", dpi=150)
plt.close()

# Category transaction value
plt.figure(figsize=(9, 5))
plt.bar(
    category["category"],
    category["transaction_value"]
)
plt.title("Transaction Value by Category")
plt.xlabel("Category")
plt.ylabel("Transaction Value")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(OUTPUT / "category_transaction_value.png", dpi=150)
plt.close()

# Bank failure rate
plt.figure(figsize=(8, 5))
plt.bar(
    bank["bank"],
    bank["failure_rate"]
)
plt.title("Bank-wise Transaction Failure Rate")
plt.xlabel("Bank")
plt.ylabel("Failure Rate (%)")
plt.tight_layout()
plt.savefig(OUTPUT / "bank_failure_rate.png", dpi=150)
plt.close()

# Failure reasons
plt.figure(figsize=(9, 5))
plt.bar(
    failure["failure_reason"],
    failure["failures"]
)
plt.title("Common Transaction Failure Reasons")
plt.xlabel("Failure Reason")
plt.ylabel("Number of Failures")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(OUTPUT / "failure_reasons.png", dpi=150)
plt.close()

# -----------------------------
# Print summary
# -----------------------------
print("\n========== PROJECT SUMMARY ==========")
print(kpis.to_string(index=False))

print("\n========== CATEGORY ANALYSIS ==========")
print(category.to_string(index=False))

print("\n========== BANK FAILURE ANALYSIS ==========")
print(bank.to_string(index=False))

print("\nAnalysis completed successfully.")
print("Check the outputs folder for CSV reports and charts.")

conn.close()
