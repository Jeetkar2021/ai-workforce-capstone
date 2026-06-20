# ==========================================================
# Script: 05_eda_adoption.py
# Purpose: Analyze AI adoption rate across industries
# Author: Jeet Kar
# Project: AI Workforce Capstone
# ==========================================================

import pandas as pd

df = pd.read_csv("./data/cleaned/ai_company_adoption_cleaned.csv")

print("="*80)
print("AI WORKFORCE CAPSTONE SUMMARY")
print("="*80)

print("\nTotal Companies:", len(df))
print("Average AI Adoption Rate:", round(df["ai_adoption_rate"].mean(), 2))
print("Average Productivity Gain:", round(df["productivity_change_percent"].mean(), 2))
print("Average Net Job Impact:", round(df["net_job_impact"].mean(), 2))

top_industry = (
    df.groupby("industry")["ai_adoption_rate"]
    .mean()
    .sort_values(ascending=False)
    .index[0]
)

print("Top AI Adoption Industry:", top_industry)