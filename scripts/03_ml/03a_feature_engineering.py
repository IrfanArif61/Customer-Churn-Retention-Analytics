"""
Feature Engineering for Churn Prediction
=========================================
Prepares the telco customer dataset for ML modelling:
- Loads data from PostgreSQL analytics table
- Encodes categorical variables
- Scales numerical features
- Exports ML-ready dataset
"""

import os
import pandas as pd
import numpy as np
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

# -----------------------
# DB Connection
# -----------------------
PG_URL = (
    f"postgresql+psycopg2://{os.getenv('PG_USER')}:{os.getenv('PG_PASSWORD')}"
    f"@{os.getenv('PG_HOST')}:{os.getenv('PG_PORT')}/{os.getenv('PG_DB')}"
)
engine = create_engine(PG_URL)

# -----------------------
# Load analytics table
# -----------------------
query = "SELECT * FROM analytics.telco_customers;"
df = pd.read_sql(query, engine)
print(f"Loaded {len(df):,} customers from analytics.telco_customers")

# -----------------------
# Handle missing values
# -----------------------
# total_charges has NULLs (new customers with tenure=0)
df["total_charges"] = pd.to_numeric(df["total_charges"], errors="coerce")
df["total_charges"] = df["total_charges"].fillna(0)

print(f"Missing values after cleanup:\n{df.isnull().sum().to_string()}")

# -----------------------
# Select features for modelling
# -----------------------
# Drop identifiers and text target
drop_cols = ["customer_id", "churn", "tenure_band"]
df_model = df.drop(columns=drop_cols, errors="ignore")

# -----------------------
# Encode categorical variables
# -----------------------
# Binary columns (Yes/No)
binary_cols = [
    "gender", "partner", "dependents", "phone_service",
    "paperless_billing"
]

for col in binary_cols:
    if col in df_model.columns:
        df_model[col] = df_model[col].map({
            "Yes": 1, "No": 0,
            "Male": 1, "Female": 0
        }).fillna(0).astype(int)

# Multi-category columns (one-hot encode)
multi_cols = [
    "multiple_lines", "internet_service", "online_security",
    "online_backup", "device_protection", "tech_support",
    "streaming_tv", "streaming_movies", "contract",
    "payment_method"
]

existing_multi = [c for c in multi_cols if c in df_model.columns]
df_model = pd.get_dummies(df_model, columns=existing_multi, drop_first=True, dtype=int)

print(f"\nFeature matrix shape: {df_model.shape}")
print(f"Target distribution:\n{df_model['churn_flag'].value_counts().to_string()}")

# -----------------------
# Export ML-ready dataset
# -----------------------
output_path = os.path.join("data", "analytics", "ml_ready_dataset.csv")
df_model.to_csv(output_path, index=False)
print(f"\nML-ready dataset saved to {output_path}")
print(f"Features: {df_model.shape[1] - 1}")
print(f"Samples: {df_model.shape[0]}")
