# Data Dictionary

This document describes all tables and views in the customer churn analytics data warehouse.

---

## Raw Layer

### `raw.telco_churn`

Raw ingestion table — loaded from the Telco Customer Churn CSV via Python chunked ingestion.

| Column | Type | Description |
|---|---|---|
| `customer_id` | TEXT | Unique customer identifier |
| `gender` | TEXT | Customer gender (Male / Female) |
| `senior_citizen` | INTEGER | Senior citizen flag (1 = Yes, 0 = No) |
| `partner` | TEXT | Has a partner (Yes / No) |
| `dependents` | TEXT | Has dependents (Yes / No) |
| `tenure` | INTEGER | Months with the company |
| `phone_service` | TEXT | Has phone service (Yes / No) |
| `multiple_lines` | TEXT | Has multiple lines (Yes / No / No phone service) |
| `internet_service` | TEXT | Internet type (DSL / Fiber optic / No) |
| `online_security` | TEXT | Online security add-on |
| `online_backup` | TEXT | Online backup add-on |
| `device_protection` | TEXT | Device protection add-on |
| `tech_support` | TEXT | Tech support add-on |
| `streaming_tv` | TEXT | Streaming TV add-on |
| `streaming_movies` | TEXT | Streaming movies add-on |
| `contract` | TEXT | Contract type (Month-to-month / One year / Two year) |
| `paperless_billing` | TEXT | Paperless billing (Yes / No) |
| `payment_method` | TEXT | Payment method |
| `monthly_charges` | NUMERIC(10,2) | Monthly charge amount |
| `total_charges` | TEXT | Total charges (text — converted in analytics) |
| `churn` | TEXT | Churn status (Yes / No) |
| `_ingested_at` | TIMESTAMP | Ingestion timestamp (auto-generated) |

---

## Analytics Layer

### `analytics.telco_customers`

Transformed analytics table with engineered features.

| Column | Type | Description |
|---|---|---|
| *(all raw columns)* | — | Inherited from `raw.telco_churn` |
| `total_charges` | NUMERIC | Converted from text; NULL → 0 |
| `churn_flag` | INTEGER | Binary churn indicator (1 = churned, 0 = retained) |
| `tenure_band` | TEXT | Lifecycle segmentation: 0-1 Year, 1-2 Years, 2-4 Years, 4+ Years |

---

## KPI Views

### `analytics.kpi_churn_overview`
| Column | Description |
|---|---|
| `total_customers` | Total customer count |
| `churned_customers` | Number of churned customers |
| `retained_customers` | Number of retained customers |
| `churn_rate` | Churn rate (%) |
| `retention_rate` | Retention rate (%) |
| `avg_tenure` | Average tenure in months |
| `avg_monthly_charges` | Average monthly charges |

### `analytics.kpi_churn_by_contract`
| Column | Description |
|---|---|
| `contract` | Contract type |
| `customers` | Customer count |
| `churned` | Churned count |
| `churn_rate` | Churn rate (%) |

### `analytics.kpi_churn_by_tenure_band`
Same structure as `kpi_churn_by_contract` but grouped by `tenure_band`.

### `analytics.kpi_revenue_risk`
| Column | Description |
|---|---|
| `total_revenue_at_risk` | Total charges from churned customers |
| `total_revenue` | Total charges from all customers |
| `revenue_at_risk_pct` | Revenue at risk as % |
| `avg_monthly_charges_churned` | Avg monthly charges (churned) |
| `avg_monthly_charges_retained` | Avg monthly charges (retained) |
| `avg_revenue_per_churned` | Avg total revenue per churned customer |

### `analytics.kpi_monthly_revenue_risk`
| Column | Description |
|---|---|
| `monthly_revenue_at_risk` | Sum of monthly charges from churned customers |
| `total_monthly_revenue` | Sum of all monthly charges |
| `monthly_revenue_at_risk_pct` | Monthly revenue at risk as % |

### `analytics.kpi_lifecycle_retention`
| Column | Description |
|---|---|
| `tenure_month` | Tenure in months |
| `total_at_tenure` | Customers at this tenure |
| `churned_at_tenure` | Churned at this tenure |
| `retained_at_tenure` | Retained at this tenure |
| `retention_rate` | Retention rate (%) at this tenure |

### `analytics.kpi_churn_by_internet_service`
Same structure as `kpi_churn_by_contract` but grouped by `internet_service`.

### `analytics.kpi_churn_by_payment_method`
Same structure but grouped by `payment_method`.

### `analytics.kpi_churn_by_senior_citizen`
Same structure but grouped by `senior_label` (Senior 65+ / Non-Senior).

### `analytics.kpi_high_risk_segments`
| Column | Description |
|---|---|
| `contract` | Contract type |
| `tenure_band` | Tenure band |
| `customers` | Customer count |
| `churned` | Churned count |
| `churn_rate` | Churn rate (%) |
| `revenue_at_risk` | Total charges from churned in segment |
| `avg_monthly_charges` | Avg monthly charges in segment |

### `analytics.kpi_revenue_risk_by_contract`
Revenue at risk grouped by contract type with monthly breakdown.

### `analytics.kpi_revenue_risk_by_internet`
Revenue at risk grouped by internet service type.

### `analytics.kpi_cumulative_churn`
| Column | Description |
|---|---|
| `tenure_month` | Tenure in months |
| `churned_at_tenure` | Churned at this month |
| `cumulative_churned` | Running total of churned |
| `hazard_rate` | Churn probability at this month (%) |
| `cumulative_churn_rate` | Cumulative churn rate (%) |

### `analytics.kpi_tenure_distribution`
Customer count and churn rate by tenure band, sorted by lifecycle stage.
