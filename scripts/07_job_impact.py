# ==========================================================
# Script: 05_eda_adoption.py
# Purpose: Analyze AI adoption rate across industries
# Author: Jeet Kar
# Project: AI Workforce Capstone
# ==========================================================


import pandas as pd
import matplotlib.pyplot as plt

print("Loading dataset...")

df = pd.read_csv("./data/cleaned/ai_company_adoption_cleaned.csv")

plt.hist(df["net_job_impact"], bins=30)
plt.title("Net Job Impact Distribution")
plt.xlabel("Net Job Impact")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

print("Mean Net Job Impact:", df["net_job_impact"].mean())
print("Median Net Job Impact:", df["net_job_impact"].median())