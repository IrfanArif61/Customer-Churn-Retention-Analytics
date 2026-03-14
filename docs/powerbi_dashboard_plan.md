# Power BI Dashboard Build Guide — Customer Churn & Retention Analytics

This document provides the complete build specification for the 5-page Power BI dashboard.
Every visual, placement, formatting rule, and data source is defined.

Build pages in order. Each page builds on the narrative of the previous.

---

# Page 1 — Executive Overview

## Purpose

Answer in 30 seconds:
- How severe is churn?
- Where is it concentrated?
- What revenue is at risk?
- At what lifecycle stage does it happen?

This page must feel calm and decisive.

---

## Layout — 3 Horizontal Sections

---

### Section 1 — Executive KPIs (Top Row)

Place **6 KPI Cards** evenly spaced across the top.

Use the new Card visual (not legacy card).

#### Cards (Left → Right)

| # | Title | Source View | Field | Format |
|---|---|---|---|---|
| 1 | Total Customers | `kpi_churn_overview` | `total_customers` | Whole number, no decimals |
| 2 | Churn Rate | `kpi_churn_overview` | `churn_rate` | Percentage, 1 decimal (e.g. 26.5%) |
| 3 | Retention Rate | `kpi_churn_overview` | `retention_rate` | Percentage, 1 decimal |
| 4 | Revenue at Risk % | `kpi_revenue_risk` | `revenue_at_risk_pct` | Percentage, 1 decimal |
| 5 | Monthly Revenue at Risk | `kpi_monthly_revenue_risk` | `monthly_revenue_at_risk` | Currency £, 0 decimals |
| 6 | Avg Charges (Churned) | `kpi_revenue_risk` | `avg_monthly_charges_churned` | Currency £, 2 decimals |

#### KPI Formatting Rules

- Big number (24-28pt font)
- Small subtitle below (10pt, grey)
- No background fill — transparent
- No borders
- Consistent card width across all 6

---

### Section 2 — Core Drivers (Middle Section)

Place **2 bar charts side-by-side** (50/50 split).

---

#### Left Visual — Churn by Contract Type

| Property | Value |
|---|---|
| **Visual Type** | Clustered Bar Chart |
| **Axis (Y)** | `contract` |
| **Values (X)** | `churn_rate` |
| **Source View** | `kpi_churn_by_contract` |
| **Sort** | Descending by churn rate |
| **Title** | Churn Rate by Contract Type |

**Color Logic:**
- Month-to-month → `#E94560` (red accent)
- One year → `#4A90D9` (medium blue)
- Two year → `#2D5F8A` (dark blue)

**Formatting:**
- Remove legend (only 1 measure)
- Remove heavy gridlines
- Show data labels (1 decimal %)
- No Y-axis title

---

#### Right Visual — Churn by Tenure Band

| Property | Value |
|---|---|
| **Visual Type** | Clustered Bar Chart |
| **Axis (Y)** | `tenure_band` |
| **Values (X)** | `churn_rate` |
| **Source View** | `kpi_churn_by_tenure_band` |
| **Sort** | Descending by churn rate |
| **Title** | Churn Rate by Customer Lifecycle Stage |

**Color Logic:**
- Highest churn band → `#E94560` (red)
- Others → `#4A90D9` (blue), with lighter shades for longer tenures

**Formatting:**
- Same rules as left visual
- Ensure tenure bands sort logically: 0-1 Year, 1-2 Years, 2-4 Years, 4+ Years

---

### Section 3 — Lifecycle Insight (Bottom)

Full-width section.

#### Line Chart — Customer Retention Curve

| Property | Value |
|---|---|
| **Visual Type** | Line Chart |
| **X-Axis** | `tenure_month` |
| **Y-Axis** | `retention_rate` |
| **Source View** | `kpi_lifecycle_retention` |
| **Title** | Customer Retention Curve by Tenure |

**Formatting:**
- Smooth line (turn on in format pane)
- Line color: `#4A90D9` (blue)
- Line width: 2.5px
- Light gridlines (10% opacity)
- **No data labels** (too many points)
- Y-axis range: 0% to 100%
- X-axis label: "Tenure (Months)"

This is your most advanced visual on Page 1.

---

### Optional — Global Slicer

Add **1 slicer only**: Contract Type

- Place in top-right corner
- Small size (not dominant)
- Dropdown style (not buttons)
- Default: "Select All"

Do NOT add more slicers.

---

### What NOT to Do on Page 1

- No pie charts
- No more than 6 KPIs
- No fancy backgrounds or gradients
- No random color usage
- No stacked bars
- Maximum 4 visuals + KPI cards

---

---

# Page 2 — Churn Drivers

## Purpose

Identify **behavioral and demographic factors** linked to churn.

Page 1 answered "What is happening?"
Page 2 answers "**Why is it happening?**"

---

## Layout — 3 Sections

---

### Section 1 — Context KPIs (Small Top-Left Row)

Place **2 small KPI cards** in the top-left corner.

| # | Title | Source | Field | Format |
|---|---|---|---|---|
| 1 | Churn Rate | `kpi_churn_overview` | `churn_rate` | Percentage, 1 decimal |
| 2 | Avg Monthly Charges | `kpi_churn_overview` | `avg_monthly_charges` | Currency £, 2 decimals |

Make these **smaller than Page 1 cards** (context only, not heroes).

---

### Section 2 — Behavioral Drivers (Main Area — 3 Bar Charts)

Place **3 clustered bar charts side-by-side** (33/33/33 split).

Each sorted descending by churn rate.

---

#### Chart 1 — Churn by Internet Service

| Property | Value |
|---|---|
| **Visual Type** | Clustered Bar Chart |
| **Axis (Y)** | `internet_service` |
| **Values (X)** | `churn_rate` |
| **Source View** | `kpi_churn_by_internet_service` |
| **Sort** | Descending by churn rate |
| **Title** | Churn Rate by Internet Service Type |

**Expected Insight:** Fiber optic shows highest churn.

---

#### Chart 2 — Churn by Payment Method

| Property | Value |
|---|---|
| **Visual Type** | Clustered Bar Chart |
| **Axis (Y)** | `payment_method` |
| **Values (X)** | `churn_rate` |
| **Source View** | `kpi_churn_by_payment_method` |
| **Sort** | Descending by churn rate |
| **Title** | Churn Rate by Payment Method |

**Expected Insight:** Electronic check shows highest churn.

---

#### Chart 3 — Churn by Senior Citizen

| Property | Value |
|---|---|
| **Visual Type** | Clustered Bar Chart |
| **Axis (Y)** | `senior_label` |
| **Values (X)** | `churn_rate` |
| **Source View** | `kpi_churn_by_senior_citizen` |
| **Sort** | Descending by churn rate |
| **Title** | Churn Rate by Age Segment |

**Expected Insight:** Senior citizens show higher churn.

---

#### Formatting Rules (All 3 Charts)

- Same color palette: highest churn → `#E94560`, others → `#4A90D9`
- Data labels on (1 decimal %)
- Remove heavy gridlines
- Remove Y-axis titles
- Keep chart titles consistent in font and size

---

### Section 3 — Risk Segment Heatmap (Bottom)

Full-width section.

#### Matrix Visual — Contract × Tenure Band Risk

| Property | Value |
|---|---|
| **Visual Type** | Matrix |
| **Rows** | `contract` |
| **Columns** | `tenure_band` |
| **Values** | `churn_rate`, `customers` |
| **Source View** | `kpi_high_risk_segments` |
| **Title** | Churn Risk Matrix — Contract × Lifecycle Stage |

**Conditional Formatting:**
- Apply **background color scale** to churn_rate column:
  - Low (< 15%) → `#1A1A2E` (dark / no highlight)
  - Medium (15-30%) → `#F5A623` (amber)
  - High (> 30%) → `#E94560` (red)
- This creates a heatmap effect inside the matrix

**Formatting:**
- Bold the row/column headers
- Right-align numeric values
- 1 decimal for churn rate, whole number for customers

This replaces a basic table with a visual that screams "analytical thinking."

---

### What NOT to Do on Page 2

- Do not duplicate Page 1 visuals
- Do not add pie charts
- Do not exceed 3 main visuals + context cards
- Do not add slicers (keep it focused)

---

---

# Page 3 — Revenue Impact & Risk

## Purpose

Quantify the **financial cost of churn**.

Page 2 answered "Why churn happens."
Page 3 answers "**What churn costs the business.**"

This is the page hiring managers remember.

---

## Layout — 3 Sections

---

### Section 1 — Financial KPIs (Top Row)

Place **4 KPI cards** across the top.

| # | Title | Source | Field | Format |
|---|---|---|---|---|
| 1 | Revenue at Risk | `kpi_revenue_risk` | `total_revenue_at_risk` | Currency £, 0 decimals |
| 2 | Revenue at Risk % | `kpi_revenue_risk` | `revenue_at_risk_pct` | Percentage, 1 decimal |
| 3 | Avg Revenue Lost per Churned Customer | `kpi_revenue_risk` | `avg_revenue_per_churned` | Currency £, 2 decimals |
| 4 | Cost of Inaction (12-Month) | DAX measure | `monthly_revenue_at_risk × 12` | Currency £, 0 decimals |

#### DAX Measure for Card 4

```dax
Cost of Inaction = 
    CALCULATE(
        SUM(kpi_monthly_revenue_risk[monthly_revenue_at_risk])
    ) * 12
```

**Subtitle for Card 4:** "Projected 12-Month Revenue Loss at Current Churn Rate"

This is the kind of metric executives care about.

---

### Section 2 — Revenue Loss Drivers (Main Area — 2 Charts Side-by-Side)

---

#### Left Chart — Revenue at Risk by Contract

| Property | Value |
|---|---|
| **Visual Type** | Clustered Bar Chart |
| **Axis (Y)** | `contract` |
| **Values (X)** | `revenue_at_risk` |
| **Source View** | `kpi_revenue_risk_by_contract` |
| **Sort** | Descending by revenue at risk |
| **Title** | Revenue at Risk by Contract Type |

**Color:** Use `#E94560` (red) for all bars — this is a loss chart.

**Expected Insight:** Month-to-month drives most revenue loss.

---

#### Right Chart — Revenue at Risk by Internet Service

| Property | Value |
|---|---|
| **Visual Type** | Clustered Bar Chart |
| **Axis (Y)** | `internet_service` |
| **Values (X)** | `revenue_at_risk` |
| **Source View** | `kpi_revenue_risk_by_internet` |
| **Sort** | Descending by revenue at risk |
| **Title** | Revenue at Risk by Internet Service |

**Color:** Same `#E94560` red.

**Expected Insight:** Fiber optic customers = highest-value churn.

---

### Section 3 — High-Risk Revenue Segments (Bottom Table)

Full-width section.

#### Table Visual — Revenue Risk by Segment

| Property | Value |
|---|---|
| **Visual Type** | Table |
| **Source View** | `kpi_high_risk_segments` |
| **Title** | High-Risk Revenue Segments |

**Columns (Left → Right):**

| Column | Format |
|---|---|
| Contract | Text |
| Tenure Band | Text |
| Customers | Whole number |
| Revenue at Risk | Currency £, 0 decimals |
| Churn Rate | Percentage, 1 decimal |

**Sort:** Revenue at Risk descending.

**Conditional Formatting:**
- Revenue at Risk column: data bars (red gradient)
- Churn Rate: background color scale (same as Page 2 heatmap)

**This table answers:** "If we could fix one segment, where should we focus?"

---

### What NOT to Do on Page 3

- Do not add pie charts
- Do not show raw customer counts without revenue
- Do not duplicate Page 2 visuals
- Use red tones **only** — this is a financial loss page

---

---

# Page 4 — Lifecycle & Retention Analysis

## Purpose

Answer:
- **When** does churn happen?
- How quickly do customers drop off?
- What does the survival pattern look like?

This page makes the project feel advanced without using ML.

---

## Layout — 4 Sections

---

### Section 1 — Lifecycle KPIs (Top Row)

Place **3 small KPI cards**.

| # | Title | Source | Field | Format |
|---|---|---|---|---|
| 1 | Average Customer Tenure | `kpi_churn_overview` | `avg_tenure` | Number, 1 decimal + "months" |
| 2 | Churn Rate (0-12 Months) | DAX measure | see below | Percentage, 1 decimal |
| 3 | Churn Rate (2+ Years) | DAX measure | see below | Percentage, 1 decimal |

#### DAX Measures

```dax
Churn Rate Early Stage = 
    CALCULATE(
        DIVIDE(
            COUNTROWS(FILTER(telco_customers, telco_customers[churn_flag] = 1)),
            COUNTROWS(telco_customers)
        ),
        telco_customers[tenure] <= 12
    )
```

```dax
Churn Rate Long Term = 
    CALCULATE(
        DIVIDE(
            COUNTROWS(FILTER(telco_customers, telco_customers[churn_flag] = 1)),
            COUNTROWS(telco_customers)
        ),
        telco_customers[tenure] > 24
    )
```

**Insight:** The contrast between Card 2 and Card 3 immediately shows lifecycle risk concentration.

---

### Section 2 — Retention Curve (Main Visual — Left 60%)

#### Line Chart — Customer Retention Curve

| Property | Value |
|---|---|
| **Visual Type** | Line Chart |
| **X-Axis** | `tenure_month` |
| **Y-Axis** | `retention_rate` |
| **Source View** | `kpi_lifecycle_retention` |
| **Title** | Customer Retention Curve by Tenure |

**Formatting:**
- Smooth line ON
- Line color: `#4A90D9` (blue)
- Line width: 2.5px
- Light gridlines (10% opacity)
- **No data labels**
- Y-axis: 0% to 100%
- X-axis label: "Tenure (Months)"

This is a duplicate of the Page 1 bottom chart — but larger here as the hero visual.

---

### Section 3 — Churn Hazard Rate (Right 40%, next to retention curve)

#### Line Chart — Churn Hazard Rate

| Property | Value |
|---|---|
| **Visual Type** | Line Chart |
| **X-Axis** | `tenure_month` |
| **Y-Axis** | `hazard_rate` |
| **Source View** | `kpi_cumulative_churn` |
| **Title** | Churn Hazard Rate by Tenure Month |

**Definition:** `hazard_rate = churned_at_month ÷ remaining_at_month`

This is more advanced than plain cumulative churn — it shows the **probability of churning at each month** given the customer has survived to that point.

**Formatting:**
- Line color: `#E94560` (red — danger signal)
- Line width: 2px
- Smooth line ON
- No data labels

**Expected Pattern:** Spike early, then flatten — showing the "danger zone" in the first months.

---

### Section 4 — Tenure Distribution (Bottom Full-Width)

#### Bar Chart — Customer Distribution by Lifecycle Stage

| Property | Value |
|---|---|
| **Visual Type** | Clustered Column Chart (vertical bars) |
| **X-Axis** | `tenure_band` |
| **Y-Axis** | `customer_count` |
| **Source View** | `kpi_tenure_distribution` |
| **Title** | Customer Distribution by Lifecycle Stage |

**Sort:** Logical tenure order (0-1, 1-2, 2-4, 4+)

**Color:** `#4A90D9` (consistent blue)

**Purpose:** Gives context to the retention curve — shows where the customer base is concentrated.

---

### Insight Callout (Optional — Recommended)

Add a **Text Box** in the bottom-right corner:

> "X% of all churn occurs within the first 12 months. After 24 months, retention stabilises significantly."

Replace X% with the actual number. This makes the page feel like a consulting deliverable.

---

### What NOT to Do on Page 4

- No pie charts
- No more than 2 line charts
- No slicers
- Do not overcrowd — this page should feel analytical and calm

---

---

# Page 5 — ML Model Results (NEW)

## Purpose

Prove the CV claim: "Built Random Forest and Logistic Regression models (AUC-ROC evaluated)."

This page shows you can combine SQL analytics with machine learning.

---

## Layout — 3 Sections

---

### Section 1 — Model Performance KPIs (Top Row)

Place **4 KPI cards** showing the best model's metrics.

| # | Title | Value | Format |
|---|---|---|---|
| 1 | Best Model | "Random Forest" (or whichever wins) | Text |
| 2 | AUC-ROC Score | from model output | Number, 2 decimals |
| 3 | Accuracy | from model output | Percentage, 1 decimal |
| 4 | Recall (Churn Class) | from model output | Percentage, 1 decimal |

*Note: Recall for churn class is the most business-relevant metric — it measures "of all actual churners, how many did we catch?"*

---

### Section 2 — Model Comparison (Main Area)

#### Left (50%) — Model Comparison Table

| Property | Value |
|---|---|
| **Visual Type** | Table |
| **Source** | `data/analytics/model_results.csv` (import) |
| **Title** | Model Performance Comparison |

**Columns:**

| Column | Format |
|---|---|
| Model | Text |
| Accuracy | Percentage, 1 decimal |
| Precision | Percentage, 1 decimal |
| Recall | Percentage, 1 decimal |
| F1 Score | Number, 2 decimals |
| AUC-ROC | Number, 2 decimals |

**Conditional Formatting:**
- Highlight highest value per column in green
- Bold the best-performing model row

---

#### Right (50%) — Feature Importance Chart

| Property | Value |
|---|---|
| **Visual Type** | Clustered Bar Chart |
| **Axis (Y)** | `feature` |
| **Values (X)** | `importance` |
| **Source** | `data/analytics/feature_importance.csv` (import) |
| **Sort** | Descending by importance |
| **Title** | Top 10 Feature Importance (Random Forest) |

**Show only top 10 features.**

**Color:** `#4A90D9` (blue gradient)

**Data Labels:** ON (2 decimals)

This shows **which factors most predict churn** — the kind of insight businesses actually use.

---

### Section 3 — Visual Proof (Bottom)

Place **2 images side-by-side** using the Image visual or embed as static images.

#### Left — AUC-ROC Curve

| Property | Value |
|---|---|
| **Visual Type** | Image (or Python visual) |
| **Source** | `screenshots/auc_roc_curve.png` |
| **Title** | AUC-ROC Curve — Model Comparison |

This image is auto-generated by the Python ML script.

---

#### Right — K-Means Cluster Scatter

| Property | Value |
|---|---|
| **Visual Type** | Image (or Python visual) |
| **Source** | `screenshots/kmeans_clusters.png` |
| **Title** | Customer Segments (K-Means Clustering) |

Scatter plot: Monthly Charges vs Tenure, colored by cluster assignment.

---

### What NOT to Do on Page 5

- Do not add too many metrics — 4 KPIs max
- Do not add slicers — ML results are static
- Do not add filters — the model was trained on the full dataset
- Keep it clean and evidence-based

---

---

# Global Design Rules (All Pages)

## Color Palette

| Usage | Color | Hex |
|---|---|---|
| Primary (bars, lines, neutral) | Blue | `#4A90D9` |
| Accent (highest risk, churn, loss) | Red | `#E94560` |
| Secondary | Dark Navy | `#1A1A2E` |
| Tertiary | Medium Blue | `#2D5F8A` |
| Warning / Medium risk | Amber | `#F5A623` |
| Background | Dark / Black | `#0D0D0D` or default dark theme |
| Text | White/Light Grey | `#FFFFFF` / `#B0B0B0` |

## Typography

- **KPI numbers:** 24-28pt, bold, white
- **KPI subtitles:** 10pt, grey
- **Chart titles:** 14pt, bold, white
- **Axis labels:** 10pt, grey
- **Data labels:** 10pt, white

## Chart Rules

- Always remove Y-axis title (redundant with chart title)
- Always show X-axis title if not obvious
- Data labels ON for bar charts, OFF for line charts
- Light gridlines only (10% opacity)
- No chart borders
- No chart backgrounds (transparent)

## Page Layout

- Top: KPI cards (15% of page height)
- Middle: Main visuals (50% of page height)
- Bottom: Supporting visual or table (35% of page height)
- Margins: consistent 12px between visuals

---

# Dashboard Flow

```
Page 1: Executive Overview    → "How bad is churn?"
Page 2: Churn Drivers         → "Why is it happening?"
Page 3: Revenue Impact        → "What does it cost?"
Page 4: Lifecycle & Retention → "When does it happen?"
Page 5: ML Model Results      → "Can we predict it?"
```

This is a complete consulting narrative.

---

# Navigation

Add navigation buttons at the top of each page:

| Button | Navigates To |
|---|---|
| Overview | Page 1 |
| Drivers | Page 2 |
| Revenue | Page 3 |
| Lifecycle | Page 4 |
| ML Models | Page 5 |

Use **bookmark navigation** or **page navigator** visual.

Style: small, top-left or top-center, subtle (not dominant).

---

# Build Order

1. Connect Power BI to PostgreSQL KPI views
2. Build Page 1 (overview — sets the design system)
3. Build Page 2 (drivers)
4. Build Page 3 (revenue — most impactful)
5. Build Page 4 (lifecycle — most advanced)
6. Import ML outputs and build Page 5
7. Add navigation buttons
8. Take screenshots for README
