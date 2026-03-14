# Architecture Diagram

```mermaid
flowchart TD
    A["📄 Raw CSV<br/>Telco Customer Churn Dataset"] --> B["🐍 Python Ingestion<br/>Chunked Loading + Schema Validation"]
    B --> C["🗄️ PostgreSQL — Raw Layer<br/>raw.telco_churn"]
    C --> D["🔧 SQL Transformation<br/>Churn Flag · Tenure Banding<br/>Total Charges Conversion"]
    D --> E["📊 Analytics Table<br/>analytics.telco_customers"]

    E --> F["📈 14 SQL KPI Views"]
    E --> G["🤖 Python ML Pipeline"]

    F --> H["kpi_churn_overview"]
    F --> I["kpi_churn_by_contract"]
    F --> J["kpi_revenue_risk"]
    F --> K["kpi_lifecycle_retention"]
    F --> L["kpi_high_risk_segments"]
    F --> M["+ 9 more views"]

    G --> N["Feature Engineering"]
    N --> O["Logistic Regression"]
    N --> P["Random Forest"]
    N --> Q["K-Means Clustering"]

    H --> R["📊 Power BI Dashboards"]
    I --> R
    J --> R
    K --> R
    L --> R
    M --> R

    O --> S["Model Outputs"]
    P --> S
    Q --> S

    S --> T["AUC-ROC Curve"]
    S --> U["Confusion Matrix"]
    S --> V["Feature Importance"]
    S --> W["Customer Segments"]

    R --> X["Page 1: Executive Overview"]
    R --> Y["Page 2: Churn Drivers"]
    R --> Z["Page 3: Revenue Impact"]
    R --> AA["Page 4: Lifecycle"]
    R --> AB["Page 5: ML Results"]

    style A fill:#1a1a2e,stroke:#e94560,color:#fff
    style B fill:#1a1a2e,stroke:#0f3460,color:#fff
    style C fill:#16213e,stroke:#0f3460,color:#fff
    style D fill:#16213e,stroke:#0f3460,color:#fff
    style E fill:#0f3460,stroke:#e94560,color:#fff
    style F fill:#0f3460,stroke:#4a90d9,color:#fff
    style G fill:#0f3460,stroke:#e94560,color:#fff
    style R fill:#e94560,stroke:#0f3460,color:#fff
    style S fill:#f5a623,stroke:#0f3460,color:#fff
```

## Pipeline Layers

| Layer | Purpose | Objects |
|---|---|---|
| **Raw** | Ingest and store raw customer data | `raw.telco_churn` |
| **Analytics** | Transform, flag churn, band tenure | `analytics.telco_customers` |
| **KPI Views** | Pre-aggregated analytical views for BI | 14 KPI views |
| **ML** | Churn prediction and customer segmentation | 3 models, 4 output files |
| **Presentation** | Interactive dashboards | 5 Power BI pages |
