SELECT 
    COUNT(*) AS total_transactions,
    COUNT(*) FILTER (WHERE status = 'SUCCESS') AS successful_transactions,
    COUNT(*) FILTER (WHERE status = 'FAILED') AS failed_transactions,
    ROUND(COUNT(*) FILTER (WHERE status = 'SUCCESS') * 100.0 / COUNT(*), 2) AS success_rate_pct,
    ROUND(COUNT(*) FILTER (WHERE status = 'FAILED') * 100.0 / COUNT(*), 2) AS failure_rate_pct,
    ROUND(SUM(amount)::numeric, 2) AS total_transaction_value,
    ROUND(AVG(amount)::numeric, 2) AS avg_transaction_value,
    COUNT(*) FILTER (WHERE is_fraud = TRUE) AS fraud_transactions,
    ROUND(COUNT(*) FILTER (WHERE is_fraud = TRUE) * 100.0 / COUNT(*), 2) AS fraud_rate_pct
FROM fact_transactions;

SELECT 
    tt.transaction_type,
    COUNT(*) AS total_txns,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 2) AS percentage,
    ROUND(SUM(f.amount)::numeric, 2) AS total_value,
    ROUND(AVG(f.amount)::numeric, 2) AS avg_value
FROM fact_transactions f
JOIN dim_transaction_type tt ON f.type_id = tt.type_id
GROUP BY tt.transaction_type
ORDER BY total_txns DESC;


SELECT 
    amount_category,
    COUNT(*) AS total_txns,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 2) AS percentage,
    ROUND(SUM(amount)::numeric, 2) AS total_value
FROM fact_transactions
GROUP BY amount_category
ORDER BY 
    CASE amount_category
        WHEN 'Low' THEN 1
        WHEN 'Medium' THEN 2
        WHEN 'High' THEN 3
        WHEN 'Very High' THEN 4
    END;


SELECT 
    tt.transaction_type,
    COUNT(*) AS total_txns,
    COUNT(*) FILTER (WHERE f.status = 'FAILED') AS failed_txns,
    ROUND(COUNT(*) FILTER (WHERE f.status = 'FAILED') * 100.0 / COUNT(*), 2) AS failure_rate_pct
FROM fact_transactions f
JOIN dim_transaction_type tt ON f.type_id = tt.type_id
GROUP BY tt.transaction_type
ORDER BY failure_rate_pct DESC;


SELECT 
    amount_category,
    COUNT(*) AS total_txns,
    COUNT(*) FILTER (WHERE status = 'FAILED') AS failed_txns,
    ROUND(COUNT(*) FILTER (WHERE status = 'FAILED') * 100.0 / COUNT(*), 2) AS failure_rate_pct
FROM fact_transactions
GROUP BY amount_category
ORDER BY failure_rate_pct DESC;



SELECT 
    transaction_hour,
    COUNT(*) AS total_txns,
    COUNT(*) FILTER (WHERE status = 'FAILED') AS failed_txns,
    ROUND(COUNT(*) FILTER (WHERE status = 'FAILED') * 100.0 / COUNT(*), 2) AS failure_rate_pct,
    ROUND(AVG(amount)::numeric, 2) AS avg_amount
FROM fact_transactions
GROUP BY transaction_hour
ORDER BY transaction_hour;



SELECT 
    d.day_of_week,
    d.is_weekend,
    COUNT(*) AS total_txns,
    ROUND(AVG(f.amount)::numeric, 2) AS avg_amount,
    COUNT(*) FILTER (WHERE f.status = 'FAILED') AS failed_txns,
    ROUND(COUNT(*) FILTER (WHERE f.status = 'FAILED') * 100.0 / COUNT(*), 2) AS failure_rate_pct
FROM fact_transactions f
JOIN dim_date d ON f.date_id = d.date_id
GROUP BY d.day_of_week, d.is_weekend
ORDER BY 
    CASE d.day_of_week
        WHEN 'Monday' THEN 1
        WHEN 'Tuesday' THEN 2
        WHEN 'Wednesday' THEN 3
        WHEN 'Thursday' THEN 4
        WHEN 'Friday' THEN 5
        WHEN 'Saturday' THEN 6
        WHEN 'Sunday' THEN 7
    END;


SELECT 
    b.bank_name AS sender_bank,
    COUNT(*) AS total_txns,
    ROUND(SUM(f.amount)::numeric, 2) AS total_value,
    ROUND(AVG(f.amount)::numeric, 2) AS avg_amount,
    COUNT(*) FILTER (WHERE f.status = 'FAILED') AS failed_txns,
    ROUND(COUNT(*) FILTER (WHERE f.status = 'FAILED') * 100.0 / COUNT(*), 2) AS failure_rate_pct
FROM fact_transactions f
JOIN dim_bank b ON f.sender_bank_id = b.bank_id
GROUP BY b.bank_name
ORDER BY total_txns DESC
LIMIT 10;



SELECT 
    b.bank_name AS sender_bank,
    COUNT(*) AS total_txns,
    COUNT(*) FILTER (WHERE f.status = 'FAILED') AS failed_txns,
    ROUND(COUNT(*) FILTER (WHERE f.status = 'FAILED') * 100.0 / COUNT(*), 2) AS failure_rate_pct
FROM fact_transactions f
JOIN dim_bank b ON f.sender_bank_id = b.bank_id
GROUP BY b.bank_name
HAVING COUNT(*) >= 2000
ORDER BY failure_rate_pct DESC
LIMIT 10;


SELECT 
    tt.transaction_type,
    COUNT(*) AS total_txns,
    COUNT(*) FILTER (WHERE f.is_fraud = TRUE) AS fraud_txns,
    ROUND(COUNT(*) FILTER (WHERE f.is_fraud = TRUE) * 100.0 / COUNT(*), 2) AS fraud_rate_pct,
    ROUND(SUM(f.amount) FILTER (WHERE f.is_fraud = TRUE)::numeric, 2) AS fraud_value
FROM fact_transactions f
JOIN dim_transaction_type tt ON f.type_id = tt.type_id
GROUP BY tt.transaction_type
ORDER BY fraud_rate_pct DESC;


SELECT 
    amount_category,
    COUNT(*) AS total_txns,
    COUNT(*) FILTER (WHERE is_fraud = TRUE) AS fraud_txns,
    ROUND(COUNT(*) FILTER (WHERE is_fraud = TRUE) * 100.0 / COUNT(*), 2) AS fraud_rate_pct
FROM fact_transactions
GROUP BY amount_category
ORDER BY fraud_rate_pct DESC;