CREATE SCHEMA IF NOT EXISTS raw;
DROP TABLE IF EXISTS raw.telco_churn;
CREATE TABLE raw.telco_churn (
    customer_id TEXT,
    gender TEXT,
    senior_citizen INTEGER,
    partner TEXT,
    dependents TEXT,
    tenure INTEGER,
    phone_service TEXT,
    multiple_lines TEXT,
    internet_service TEXT,
    online_security TEXT,
    online_backup TEXT,
    device_protection TEXT,
    tech_support TEXT,
    streaming_tv TEXT,
    streaming_movies TEXT,
    contract TEXT,
    paperless_billing TEXT,
    payment_method TEXT,
    monthly_charges NUMERIC(10, 2),
    total_charges TEXT,
    churn TEXT,
    _ingested_at TIMESTAMP DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS idx_telco_customer_id ON raw.telco_churn(customer_id);
CREATE INDEX IF NOT EXISTS idx_telco_contract ON raw.telco_churn(contract);
CREATE INDEX IF NOT EXISTS idx_telco_churn ON raw.telco_churn(churn);