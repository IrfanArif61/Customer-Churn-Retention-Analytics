CREATE SCHEMA IF NOT EXISTS analytics;
DROP TABLE IF EXISTS analytics.telco_customers;
CREATE TABLE analytics.telco_customers AS
SELECT customer_id,
    gender,
    senior_citizen,
    partner,
    dependents,
    tenure,
    phone_service,
    multiple_lines,
    internet_service,
    online_security,
    online_backup,
    device_protection,
    tech_support,
    streaming_tv,
    streaming_movies,
    contract,
    paperless_billing,
    payment_method,
    monthly_charges,
    -- Convert total_charges safely
    CASE
        WHEN TRIM(total_charges) = '' THEN NULL
        ELSE total_charges::NUMERIC
    END AS total_charges,
    churn,
    -- Binary churn flag
    CASE
        WHEN churn = 'Yes' THEN 1
        ELSE 0
    END AS churn_flag,
    -- Tenure banding
    CASE
        WHEN tenure <= 12 THEN '0-1 Year'
        WHEN tenure <= 24 THEN '1-2 Years'
        WHEN tenure <= 48 THEN '2-4 Years'
        ELSE '4+ Years'
    END AS tenure_band
FROM raw.telco_churn;
SELECT COUNT(*)
FROM analytics.telco_customers;