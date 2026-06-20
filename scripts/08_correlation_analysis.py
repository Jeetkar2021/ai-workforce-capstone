# ==========================================================
# Script: 05_eda_adoption.py
# Purpose: Analyze AI adoption rate across industries
# Author: Jeet Kar
# Project: AI Workforce Capstone
# ==========================================================

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("./data/cleaned/ai_company_adoption_cleaned.csv")

corr = df[
    [
        "ai_adoption_rate",
        "productivity_change_percent",
        "net_job_impact",
        "employee_satisfaction_score"
    ]
].corr()

print(corr)

plt.figure(figsize=(6, 4))
plt.imshow(corr)
plt.colorbar()
plt.xticks(range(len(corr.columns)), corr.columns, rotation=45)
plt.yticks(range(len(corr.columns)), corr.columns)
plt.tight_layout()
plt.show()