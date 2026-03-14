-- ============================================================
-- KPI Views for Customer Churn & Retention Analytics Dashboard
-- Project: Telco Customer Churn
-- ============================================================

-- ============================================================
-- PAGE 1 — EXECUTIVE OVERVIEW
-- ============================================================

-- 1) kpi_churn_overview — Master overview KPIs
DROP VIEW IF EXISTS analytics.kpi_churn_overview;
CREATE VIEW analytics.kpi_churn_overview AS
SELECT
    COUNT(*)                                                    AS total_customers,
    SUM(churn_flag)                                             AS churned_customers,
    COUNT(*) - SUM(churn_flag)                                  AS retained_customers,
    ROUND(100.0 * SUM(churn_flag) / COUNT(*), 2)                AS churn_rate,
    ROUND(100.0 * (COUNT(*) - SUM(churn_flag)) / COUNT(*), 2)   AS retention_rate,
    ROUND(AVG(tenure), 1)                                       AS avg_tenure,
    ROUND(AVG(monthly_charges), 2)                              AS avg_monthly_charges
FROM analytics.telco_customers;


-- 2) kpi_churn_by_contract — Churn rate by contract type
DROP VIEW IF EXISTS analytics.kpi_churn_by_contract;
CREATE VIEW analytics.kpi_churn_by_contract AS
SELECT
    contract,
    COUNT(*)                                                    AS customers,
    SUM(churn_flag)                                             AS churned,
    ROUND(100.0 * SUM(churn_flag) / COUNT(*), 2)                AS churn_rate
FROM analytics.telco_customers
GROUP BY contract
ORDER BY churn_rate DESC;


-- 3) kpi_churn_by_tenure_band — Churn rate by lifecycle stage
DROP VIEW IF EXISTS analytics.kpi_churn_by_tenure_band;
CREATE VIEW analytics.kpi_churn_by_tenure_band AS
SELECT
    tenure_band,
    COUNT(*)                                                    AS customers,
    SUM(churn_flag)                                             AS churned,
    ROUND(100.0 * SUM(churn_flag) / COUNT(*), 2)                AS churn_rate
FROM analytics.telco_customers
GROUP BY tenure_band
ORDER BY churn_rate DESC;


-- 4) kpi_revenue_risk — Revenue at risk from churned customers
DROP VIEW IF EXISTS analytics.kpi_revenue_risk;
CREATE VIEW analytics.kpi_revenue_risk AS
SELECT
    SUM(CASE WHEN churn_flag = 1 THEN total_charges ELSE 0 END)         AS total_revenue_at_risk,
    SUM(total_charges)                                                   AS total_revenue,
    ROUND(
        100.0 * SUM(CASE WHEN churn_flag = 1 THEN total_charges ELSE 0 END)
        / NULLIF(SUM(total_charges), 0)
    , 2)                                                                 AS revenue_at_risk_pct,
    ROUND(
        AVG(CASE WHEN churn_flag = 1 THEN monthly_charges END)
    , 2)                                                                 AS avg_monthly_charges_churned,
    ROUND(
        AVG(CASE WHEN churn_flag = 0 THEN monthly_charges END)
    , 2)                                                                 AS avg_monthly_charges_retained,
    ROUND(
        AVG(CASE WHEN churn_flag = 1 THEN total_charges END)
    , 2)                                                                 AS avg_revenue_per_churned
FROM analytics.telco_customers;


-- 5) kpi_monthly_revenue_risk — Monthly revenue at risk
DROP VIEW IF EXISTS analytics.kpi_monthly_revenue_risk;
CREATE VIEW analytics.kpi_monthly_revenue_risk AS
SELECT
    SUM(CASE WHEN churn_flag = 1 THEN monthly_charges ELSE 0 END)       AS monthly_revenue_at_risk,
    SUM(monthly_charges)                                                 AS total_monthly_revenue,
    ROUND(
        100.0 * SUM(CASE WHEN churn_flag = 1 THEN monthly_charges ELSE 0 END)
        / NULLIF(SUM(monthly_charges), 0)
    , 2)                                                                 AS monthly_revenue_at_risk_pct
FROM analytics.telco_customers;


-- 6) kpi_lifecycle_retention — Per-tenure-month retention rate
DROP VIEW IF EXISTS analytics.kpi_lifecycle_retention;
CREATE VIEW analytics.kpi_lifecycle_retention AS
WITH tenure_counts AS (
    SELECT
        tenure                                                          AS tenure_month,
        COUNT(*)                                                        AS total_at_tenure,
        SUM(churn_flag)                                                 AS churned_at_tenure,
        COUNT(*) - SUM(churn_flag)                                      AS retained_at_tenure
    FROM analytics.telco_customers
    GROUP BY tenure
)
SELECT
    tenure_month,
    total_at_tenure,
    churned_at_tenure,
    retained_at_tenure,
    ROUND(100.0 * retained_at_tenure / NULLIF(total_at_tenure, 0), 2)   AS retention_rate
FROM tenure_counts
ORDER BY tenure_month;


-- ============================================================
-- PAGE 2 — CHURN DRIVERS
-- ============================================================

-- 7) kpi_churn_by_internet_service — Churn by internet service type
DROP VIEW IF EXISTS analytics.kpi_churn_by_internet_service;
CREATE VIEW analytics.kpi_churn_by_internet_service AS
SELECT
    internet_service,
    COUNT(*)                                                    AS customers,
    SUM(churn_flag)                                             AS churned,
    ROUND(100.0 * SUM(churn_flag) / COUNT(*), 2)                AS churn_rate
FROM analytics.telco_customers
GROUP BY internet_service
ORDER BY churn_rate DESC;


-- 8) kpi_churn_by_payment_method — Churn by payment method
DROP VIEW IF EXISTS analytics.kpi_churn_by_payment_method;
CREATE VIEW analytics.kpi_churn_by_payment_method AS
SELECT
    payment_method,
    COUNT(*)                                                    AS customers,
    SUM(churn_flag)                                             AS churned,
    ROUND(100.0 * SUM(churn_flag) / COUNT(*), 2)                AS churn_rate
FROM analytics.telco_customers
GROUP BY payment_method
ORDER BY churn_rate DESC;


-- 9) kpi_churn_by_senior_citizen — Churn by age segment
DROP VIEW IF EXISTS analytics.kpi_churn_by_senior_citizen;
CREATE VIEW analytics.kpi_churn_by_senior_citizen AS
SELECT
    CASE
        WHEN senior_citizen = 1 THEN 'Senior (65+)'
        ELSE 'Non-Senior'
    END                                                         AS senior_label,
    COUNT(*)                                                    AS customers,
    SUM(churn_flag)                                             AS churned,
    ROUND(100.0 * SUM(churn_flag) / COUNT(*), 2)                AS churn_rate
FROM analytics.telco_customers
GROUP BY senior_citizen
ORDER BY churn_rate DESC;


-- 10) kpi_high_risk_segments — Contract × Tenure Band interaction
DROP VIEW IF EXISTS analytics.kpi_high_risk_segments;
CREATE VIEW analytics.kpi_high_risk_segments AS
SELECT
    contract,
    tenure_band,
    COUNT(*)                                                    AS customers,
    SUM(churn_flag)                                             AS churned,
    ROUND(100.0 * SUM(churn_flag) / COUNT(*), 2)                AS churn_rate,
    SUM(CASE WHEN churn_flag = 1 THEN total_charges ELSE 0 END) AS revenue_at_risk,
    ROUND(AVG(monthly_charges), 2)                              AS avg_monthly_charges
FROM analytics.telco_customers
GROUP BY contract, tenure_band
ORDER BY churn_rate DESC;


-- ============================================================
-- PAGE 3 — REVENUE IMPACT & RISK
-- ============================================================

-- 11) kpi_revenue_risk_by_contract — Revenue at risk by contract
DROP VIEW IF EXISTS analytics.kpi_revenue_risk_by_contract;
CREATE VIEW analytics.kpi_revenue_risk_by_contract AS
SELECT
    contract,
    COUNT(*)                                                            AS customers,
    SUM(CASE WHEN churn_flag = 1 THEN 1 ELSE 0 END)                    AS churned,
    SUM(CASE WHEN churn_flag = 1 THEN total_charges ELSE 0 END)         AS revenue_at_risk,
    SUM(CASE WHEN churn_flag = 1 THEN monthly_charges ELSE 0 END)       AS monthly_revenue_at_risk,
    ROUND(100.0 * SUM(churn_flag) / COUNT(*), 2)                        AS churn_rate
FROM analytics.telco_customers
GROUP BY contract
ORDER BY revenue_at_risk DESC;


-- 12) kpi_revenue_risk_by_internet — Revenue at risk by internet service
DROP VIEW IF EXISTS analytics.kpi_revenue_risk_by_internet;
CREATE VIEW analytics.kpi_revenue_risk_by_internet AS
SELECT
    internet_service,
    COUNT(*)                                                            AS customers,
    SUM(CASE WHEN churn_flag = 1 THEN 1 ELSE 0 END)                    AS churned,
    SUM(CASE WHEN churn_flag = 1 THEN total_charges ELSE 0 END)         AS revenue_at_risk,
    SUM(CASE WHEN churn_flag = 1 THEN monthly_charges ELSE 0 END)       AS monthly_revenue_at_risk,
    ROUND(100.0 * SUM(churn_flag) / COUNT(*), 2)                        AS churn_rate
FROM analytics.telco_customers
GROUP BY internet_service
ORDER BY revenue_at_risk DESC;


-- ============================================================
-- PAGE 4 — LIFECYCLE & RETENTION
-- ============================================================

-- 13) kpi_cumulative_churn — Cumulative churn + hazard rate by tenure
DROP VIEW IF EXISTS analytics.kpi_cumulative_churn;
CREATE VIEW analytics.kpi_cumulative_churn AS
WITH tenure_counts AS (
    SELECT
        tenure                                                          AS tenure_month,
        COUNT(*)                                                        AS total_at_tenure,
        SUM(churn_flag)                                                 AS churned_at_tenure
    FROM analytics.telco_customers
    GROUP BY tenure
),
running AS (
    SELECT
        tenure_month,
        total_at_tenure,
        churned_at_tenure,
        SUM(churned_at_tenure) OVER (ORDER BY tenure_month)             AS cumulative_churned,
        SUM(total_at_tenure) OVER (ORDER BY tenure_month)               AS cumulative_total,
        ROUND(
            100.0 * churned_at_tenure / NULLIF(total_at_tenure, 0)
        , 2)                                                            AS hazard_rate
    FROM tenure_counts
)
SELECT
    tenure_month,
    total_at_tenure,
    churned_at_tenure,
    cumulative_churned,
    cumulative_total,
    hazard_rate,
    ROUND(100.0 * cumulative_churned / NULLIF(cumulative_total, 0), 2)  AS cumulative_churn_rate
FROM running
ORDER BY tenure_month;


-- 14) kpi_tenure_distribution — Customer count by tenure band
DROP VIEW IF EXISTS analytics.kpi_tenure_distribution;
CREATE VIEW analytics.kpi_tenure_distribution AS
SELECT
    tenure_band,
    COUNT(*)                                                    AS customer_count,
    SUM(churn_flag)                                             AS churned_count,
    COUNT(*) - SUM(churn_flag)                                  AS retained_count,
    ROUND(100.0 * SUM(churn_flag) / COUNT(*), 2)                AS churn_rate
FROM analytics.telco_customers
GROUP BY tenure_band
ORDER BY
    CASE tenure_band
        WHEN '0-1 Year'  THEN 1
        WHEN '1-2 Years' THEN 2
        WHEN '2-4 Years' THEN 3
        WHEN '4+ Years'  THEN 4
    END;
