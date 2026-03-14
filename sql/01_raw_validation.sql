SELECT COUNT(*)
FROM raw.telco_churn;
SELECT customer_id,
    COUNT(*)
FROM raw.telco_churn
GROUP BY 1
HAVING COUNT(*) > 1;
SELECT COUNT(*)
FROM raw.telco_churn
WHERE total_charges IS NULL
    OR TRIM(total_charges) = '';
SELECT churn,
    COUNT(*) AS customers,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER(), 2) AS pct
FROM raw.telco_churn
GROUP BY 1;
SELECT contract,
    churn,
    COUNT(*) AS customers
FROM raw.telco_churn
GROUP BY 1,
    2
ORDER BY 1,
    2;
SELECT SUM(
        CASE
            WHEN customer_id IS NULL THEN 1
            ELSE 0
        END
    ) AS null_customer_id,
    SUM(
        CASE
            WHEN tenure IS NULL THEN 1
            ELSE 0
        END
    ) AS null_tenure,
    SUM(
        CASE
            WHEN monthly_charges IS NULL THEN 1
            ELSE 0
        END
    ) AS null_monthly_charges
FROM raw.telco_churn;
SELECT churn,
    COUNT(*)
FROM raw.telco_churn
GROUP BY 1;
SELECT COUNT(*)
FROM raw.telco_churn
WHERE total_charges IS NULL
    OR total_charges = '';
SELECT tenure
FROM raw.telco_churn;