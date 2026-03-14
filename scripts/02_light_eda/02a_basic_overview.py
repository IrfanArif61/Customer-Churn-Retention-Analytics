import os
import pandas as pd

CSV_PATH = os.path.join("data", "raw", "Telco-Customer-Churn.csv")

df = pd.read_csv(CSV_PATH)

print("\nShape:")
print(df.shape)

print("\nColumn types:")
print(df.dtypes)

print("\nNull values per column:")
print(df.isnull().sum())

print("\nChurn distribution:")
print(df["Churn"].value_counts())

print("\nContract distribution:")
print(df["Contract"].value_counts())

print("\nInternetService distribution:")
print(df["InternetService"].value_counts())

print("\nNumeric summary:")
print(df.describe())