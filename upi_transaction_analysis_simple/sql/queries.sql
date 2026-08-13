-- 1. Total transactions
SELECT COUNT(*) AS total_transactions
FROM transactions;

-- 2. Total transaction value
SELECT ROUND(SUM(amount), 2) AS total_transaction_value
FROM transactions;

-- 3. Average transaction value
SELECT ROUND(AVG(amount), 2) AS average_transaction_value
FROM transactions;

-- 4. Success and failure count
SELECT status, COUNT(*) AS transaction_count
FROM transactions
GROUP BY status;

-- 5. Monthly transaction trend
SELECT
    SUBSTR(transaction_date, 1, 7) AS month,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount), 2) AS transaction_value
FROM transactions
GROUP BY month
ORDER BY month;

-- 6. Category-wise analysis
SELECT
    category,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount), 2) AS transaction_value,
    ROUND(AVG(amount), 2) AS average_transaction_value
FROM transactions
GROUP BY category
ORDER BY transaction_value DESC;

-- 7. Bank-wise failure rate
SELECT
    bank,
    COUNT(*) AS total_transactions,
    SUM(CASE WHEN status = 'FAILED' THEN 1 ELSE 0 END) AS failed_transactions,
    ROUND(
        100.0 * SUM(CASE WHEN status = 'FAILED' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS failure_rate
FROM transactions
GROUP BY bank
ORDER BY failure_rate DESC;

-- 8. Failure reasons
SELECT
    failure_reason,
    COUNT(*) AS failures
FROM transactions
WHERE status = 'FAILED'
GROUP BY failure_reason
ORDER BY failures DESC;

-- 9. City-wise transaction value
SELECT
    city,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount), 2) AS transaction_value
FROM transactions
GROUP BY city
ORDER BY transaction_value DESC;

-- 10. Payment-method analysis
SELECT
    payment_method,
    COUNT(*) AS transaction_count,
    ROUND(AVG(amount), 2) AS average_transaction_value
FROM transactions
GROUP BY payment_method
ORDER BY transaction_count DESC;
