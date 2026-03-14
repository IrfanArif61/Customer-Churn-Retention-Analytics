# Customer Churn & Retention Analytics Platform

An end-to-end analytics project built with **Python, PostgreSQL, scikit-learn, and Power BI** to analyze customer churn drivers, quantify revenue at risk, model churn prediction, and deliver lifecycle retention insights across **7,000+ telecom customers**.

This project simulates how telecom analysts and retention teams monitor:
- churn rates and retention patterns
- revenue at risk from churned segments
- behavioral and demographic churn drivers
- customer lifecycle retention curves
- predictive churn modelling with machine learning

---

## Project Overview

The platform ingests customer data from the **Telco Customer Churn dataset**, loads it into a PostgreSQL data warehouse, transforms it through an analytics table with engineered features, builds **14 SQL KPI views**, trains **3 ML models**, and delivers interactive dashboards in Power BI.

### Key Capabilities
- Python ingestion pipeline with schema validation and chunked loading
- SQL-based analytics table with churn flags, tenure banding, and revenue derivations
- 14 KPI views covering executive overview, churn drivers, revenue risk, and lifecycle retention
- Machine learning pipeline: Logistic Regression, Random Forest, K-Means Clustering
- AUC-ROC evaluation, feature importance, and customer segmentation
- 5-page Power BI dashboard suite for executive and analytical reporting

---

## Tech Stack

- **Python** — data ingestion, EDA, feature engineering, ML modelling
- **PostgreSQL / Neon** — raw warehouse, analytics layer, KPI views
- **SQL** — data transformation, KPI calculations, analytical views
- **scikit-learn** — Logistic Regression, Random Forest, K-Means, AUC-ROC
- **Power BI** — interactive dashboards and DAX measures
- **Matplotlib / Seaborn** — model evaluation plots
- **VS Code** — development environment
- **Git** — version control

---

## Architecture

```
Raw CSV (Telco Customer Churn)
      ↓
Python Ingestion (chunked loading + schema validation)
      ↓
PostgreSQL — Raw Layer
  - raw.telco_churn
      ↓
SQL Transformation Layer
  - total_charges conversion
  - binary churn flag
  - tenure banding
      ↓
PostgreSQL — Analytics Layer
  - analytics.telco_customers
      ↓
  ┌────────────────────────────┐
  │                            │
  ↓                            ↓
14 SQL KPI Views          Python ML Pipeline
  - churn overview          - Feature engineering
  - churn by contract       - Logistic Regression
  - revenue risk            - Random Forest
  - lifecycle retention     - K-Means clustering
  - high-risk segments      - AUC-ROC evaluation
      ↓                        ↓
Power BI Dashboards      Model Outputs
  (5 pages)               - AUC-ROC curve
                           - Confusion matrix
                           - Feature importance
                           - Customer segments
```

---

## Data Model

### Raw Table

`raw.telco_churn` — raw ingestion table (21 columns)

### Analytics Table

`analytics.telco_customers` — transformed table with:
- `churn_flag` — binary churn indicator (1 = churned)
- `tenure_band` — lifecycle segmentation (0-1 Year, 1-2 Years, 2-4 Years, 4+ Years)
- `total_charges` — converted from text to numeric

### KPI Views (14 views across 4 dashboard pages)

| View | Purpose | Dashboard Page |
|---|---|---|
| `kpi_churn_overview` | Master KPIs: churn rate, retention, avg tenure | Overview |
| `kpi_churn_by_contract` | Churn by contract type | Overview, Drivers |
| `kpi_churn_by_tenure_band` | Churn by lifecycle stage | Overview, Drivers |
| `kpi_revenue_risk` | Total and % revenue at risk | Overview, Revenue |
| `kpi_monthly_revenue_risk` | Monthly revenue exposure | Overview |
| `kpi_lifecycle_retention` | Per-month retention rate | Overview, Lifecycle |
| `kpi_churn_by_internet_service` | Churn by internet type | Drivers |
| `kpi_churn_by_payment_method` | Churn by payment method | Drivers |
| `kpi_churn_by_senior_citizen` | Churn by age segment | Drivers |
| `kpi_high_risk_segments` | Contract × Tenure risk matrix | Drivers, Revenue |
| `kpi_revenue_risk_by_contract` | Revenue loss by contract | Revenue |
| `kpi_revenue_risk_by_internet` | Revenue loss by internet | Revenue |
| `kpi_cumulative_churn` | Cumulative churn + hazard rate | Lifecycle |
| `kpi_tenure_distribution` | Customer count by tenure band | Lifecycle |

---

## Machine Learning Pipeline

### Models Implemented

| Model | Type | Purpose |
|---|---|---|
| **Logistic Regression** | Supervised (classification) | Interpretable baseline for churn prediction |
| **Random Forest** | Supervised (ensemble) | Higher accuracy with feature importance |
| **K-Means Clustering** | Unsupervised | Customer segmentation into risk groups |

### Evaluation Metrics
- Accuracy, Precision, Recall, F1 Score
- **AUC-ROC** curve comparison
- Confusion matrix
- Top 10 feature importance (Random Forest)

### ML Outputs

| Output | Path |
|---|---|
| Model comparison table | `data/analytics/model_results.csv` |
| Feature importance | `data/analytics/feature_importance.csv` |
| Customer clusters | `data/analytics/customer_clusters.csv` |
| AUC-ROC curve | `screenshots/auc_roc_curve.png` |
| Confusion matrix | `screenshots/confusion_matrix.png` |
| Feature importance chart | `screenshots/feature_importance.png` |
| K-Means cluster scatter | `screenshots/kmeans_clusters.png` |

---

## Dashboard Pages

### 1. Executive Overview
High-level churn monitoring with KPIs (churn rate, retention rate, revenue at risk), churn by contract type, churn by tenure band, and customer retention curve.

### 2. Churn Drivers
Behavioral and demographic driver analysis: churn by internet service, payment method, age segment, and a Contract × Tenure risk heatmap.

### 3. Revenue Impact & Risk
Financial quantification of churn: revenue at risk, cost of inaction (12-month projection), and revenue loss by contract and internet service.

### 4. Lifecycle & Retention
Lifecycle analysis: retention curve, churn hazard rate, early-stage vs long-term churn, and customer tenure distribution.

### 5. ML Model Results
Model performance comparison, AUC-ROC curves, feature importance, and K-Means customer segmentation scatter plot.

---

## Project Structure

```
telco-customer-churn/
│
├── data/
│   ├── raw/                    # raw CSV dataset
│   └── analytics/              # ML outputs, model results
│
├── scripts/
│   ├── 01_ingest_raw/          # Python ingestion pipeline
│   │   ├── 01a_test_connection.py
│   │   └── 01b_ingest_telco.py
│   ├── 02_light_eda/           # exploratory data analysis
│   │   └── 02a_basic_overview.py
│   └── 03_ml/                  # machine learning pipeline
│       ├── 03a_feature_engineering.py
│       └── 03b_churn_models.py
│
├── sql/
│   ├── 00_create_raw.sql           # raw schema + table
│   ├── 01_raw_validation.sql       # data quality checks
│   ├── 02_build_analytics_table.sql # analytics table
│   └── 03_kpi_churn_views.sql      # 14 KPI views
│
├── screenshots/                # dashboard + ML output images
├── docs/                       # architecture, data dictionary, dashboard plan
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## How to Run

### 1. Clone the repository

```bash
git clone <your-repo-link>
cd telco-customer-churn
```

### 2. Create and activate virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
PG_HOST=your_host
PG_PORT=5432
PG_DB=telco_churn_db
PG_USER=your_user
PG_PASSWORD=your_password
```

### 5. Build database objects

Run in pgAdmin:

1. `sql/00_create_raw.sql` — create raw schema and table
2. `sql/01_raw_validation.sql` — validate raw data

### 6. Run the ingestion pipeline

```bash
python scripts/01_ingest_raw/01a_test_connection.py
python scripts/01_ingest_raw/01b_ingest_telco.py
```

### 7. Build the analytics layer

Run in pgAdmin:

3. `sql/02_build_analytics_table.sql` — build analytics table
4. `sql/03_kpi_churn_views.sql` — create 14 KPI views

### 8. Run the ML pipeline

```bash
python scripts/03_ml/03a_feature_engineering.py
python scripts/03_ml/03b_churn_models.py
```

### 9. Open the Power BI dashboard

Connect Power BI to the PostgreSQL KPI views and explore the 5 dashboard pages.

---

## Key Outcomes

* Built a complete churn analytics pipeline from raw data ingestion to ML prediction and BI dashboards
* Processed **7,000+ customer records** with 21 feature dimensions
* Designed **14 SQL KPI views** covering churn rate, revenue risk, lifecycle retention, and segment analysis
* Trained **3 ML models** (Logistic Regression, Random Forest, K-Means) with AUC-ROC evaluation
* Built a **5-page Power BI dashboard** covering executive overview, churn drivers, revenue impact, lifecycle retention, and ML results
* Quantified revenue at risk and identified high-churn segments (month-to-month, early-tenure, fiber optic)

---

## Example CV Bullet

Analysed **7,000+ telecom customers** using **Python, PostgreSQL, scikit-learn, and Power BI** — engineered **14 SQL KPI views** for churn rate, retention, and revenue-at-risk; built **Logistic Regression, Random Forest, and K-Means models** (AUC-ROC evaluated) to predict churn and segment customers; delivered **5-page Power BI dashboard** with lifecycle retention curves, driver analysis, and financial impact quantification.

---

## Future Improvements

* Add **survival analysis** (Kaplan-Meier curves) for more rigorous retention modelling
* Implement **SHAP values** for model interpretability
* Build a **customer scoring API** for real-time churn prediction
* Add **A/B test simulation** for retention campaign effectiveness
* Automate the pipeline with **scheduled ETL refresh**
* Deploy to a **cloud environment** (AWS/GCP)

---

## Author

**Irfan Arif**
MSc FinTech & Trading | BSCS
Focused on data analytics, churn prediction, customer segmentation, and business intelligence
