DROP TABLE IF EXISTS transactions;

CREATE TABLE transactions (
    transaction_id TEXT PRIMARY KEY,
    customer_id TEXT,
    transaction_date TEXT,
    amount REAL,
    category TEXT,
    bank TEXT,
    city TEXT,
    payment_method TEXT,
    status TEXT,
    failure_reason TEXT
);
