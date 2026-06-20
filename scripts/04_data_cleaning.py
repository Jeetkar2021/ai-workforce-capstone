# ==========================================================
# Script: 05_eda_adoption.py
# Purpose: Analyze AI adoption rate across industries
# Author: Jeet Kar
# Project: AI Workforce Capstone
# ==========================================================

import pandas as pd
import os

print("Starting data cleaning...")

df = pd.read_csv("./data/raw/ai_company_adoption.csv")

df["net_job_impact"] = df["jobs_created"] - df["jobs_displaced"]

df = df.drop_duplicates()
df = df.fillna(0)

output_path = "./data/cleaned/ai_company_adoption_cleaned.csv"

os.makedirs("./data/cleaned", exist_ok=True)
df.to_csv(output_path, index=False)

print("Cleaning completed!")
print("Saved to:", output_path)
print("Final shape:", df.shape)