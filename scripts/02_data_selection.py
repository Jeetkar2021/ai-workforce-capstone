# ==========================================================
# Script: 05_eda_adoption.py
# Purpose: Analyze AI adoption rate across industries
# Author: Jeet Kar
# Project: AI Workforce Capstone
# ==========================================================


import pandas as pd

df = pd.read_csv("./data/raw/ai_company_adoption.csv")

print(df.dtypes)

numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns.tolist()
categorical_cols = df.select_dtypes(include=["object", "str"]).columns.tolist()

print("\nNUMERIC COLUMNS")
print(numeric_cols)

print("\nCATEGORICAL COLUMNS")
print(categorical_cols)