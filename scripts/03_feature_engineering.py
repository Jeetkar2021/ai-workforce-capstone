# ==========================================================
# Script: 05_eda_adoption.py
# Purpose: Analyze AI adoption rate across industries
# Author: Jeet Kar
# Project: AI Workforce Capstone
# ==========================================================

import pandas as pd

print("Script started...")

file_path = r"./data/raw/ai_company_adoption.csv"
df = pd.read_csv(file_path)

df["net_job_impact"] = df["jobs_created"] - df["jobs_displaced"]

print("New column created successfully")
print(df[["jobs_created", "jobs_displaced", "net_job_impact"]].head())