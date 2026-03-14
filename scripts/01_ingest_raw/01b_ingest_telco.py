import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

# -----------------------
# Paths
# -----------------------
CSV_PATH = os.path.join("data", "raw", "Telco-Customer-Churn.csv")

# -----------------------
# DB connection from .env
# -----------------------
PG_HOST = os.getenv("PG_HOST")
PG_PORT = os.getenv("PG_PORT")
PG_DB = os.getenv("PG_DB")
PG_USER = os.getenv("PG_USER")
PG_PASSWORD = os.getenv("PG_PASSWORD")

if not all([PG_HOST, PG_PORT, PG_DB, PG_USER, PG_PASSWORD]):
    raise ValueError("Missing DB env vars. Check your .env file.")

PG_URL = f"postgresql+psycopg2://{PG_USER}:{PG_PASSWORD}@{PG_HOST}:{PG_PORT}/{PG_DB}"
engine = create_engine(PG_URL)

# -----------------------
# 0) Connection test
# -----------------------
with engine.connect() as conn:
    print("DB connection OK:", conn.execute(text("SELECT 1")).scalar())

# -----------------------
# 1) clear table while testing
# -----------------------
with engine.begin() as conn:
    conn.execute(text("TRUNCATE TABLE raw.telco_churn;"))
print("raw.telco_churn truncated")

# -----------------------
# 2) Ingest in chunks
# -----------------------
required_cols = {
    "customerID", "gender", "SeniorCitizen", "Partner", "Dependents", "tenure",
    "PhoneService", "MultipleLines", "InternetService", "OnlineSecurity",
    "OnlineBackup", "DeviceProtection", "TechSupport", "StreamingTV",
    "StreamingMovies", "Contract", "PaperlessBilling", "PaymentMethod",
    "MonthlyCharges", "TotalCharges", "Churn"
}

chunk_size = 20_000
total_rows = 0

for i, chunk in enumerate(pd.read_csv(CSV_PATH, chunksize=chunk_size)):
    # Schema check on first chunk only
    if i == 0:
        missing = required_cols - set(chunk.columns)
        if missing:
            raise ValueError(f"Missing columns in CSV: {missing}")
        print("CSV schema OK")

    chunk = chunk.rename(columns={
    "customerID": "customer_id",
    "SeniorCitizen": "senior_citizen",

    "Partner": "partner",
    "Dependents": "dependents",
    "Contract": "contract",

    "PhoneService": "phone_service",
    "MultipleLines": "multiple_lines",
    "InternetService": "internet_service",
    "OnlineSecurity": "online_security",
    "OnlineBackup": "online_backup",
    "DeviceProtection": "device_protection",
    "TechSupport": "tech_support",
    "StreamingTV": "streaming_tv",
    "StreamingMovies": "streaming_movies",
    "PaperlessBilling": "paperless_billing",
    "PaymentMethod": "payment_method",
    "MonthlyCharges": "monthly_charges",
    "TotalCharges": "total_charges",
    "Churn": "churn"
})

    # Light cleaning (ingestion only)
    # Trim all object/string columns
    for col in chunk.select_dtypes(include=["object"]).columns:
        chunk[col] = chunk[col].astype("string").str.strip()

    # Basic dtypes (keep total_charges as TEXT in raw)
    chunk["senior_citizen"] = pd.to_numeric(chunk["senior_citizen"], errors="coerce").fillna(0).astype("int64")
    chunk["tenure"] = pd.to_numeric(chunk["tenure"], errors="coerce").fillna(0).astype("int64")
    chunk["monthly_charges"] = pd.to_numeric(chunk["monthly_charges"], errors="coerce")

    # Write chunk
    chunk.to_sql(
        name="telco_churn",
        schema="raw",
        con=engine,
        if_exists="append",
        index=False,
        method="multi",
        chunksize=5000
    )

    total_rows += len(chunk)
    print(f" Chunk {i+1} loaded | rows so far: {total_rows:,}")

print(f"\n Done. Total rows loaded: {total_rows:,}")