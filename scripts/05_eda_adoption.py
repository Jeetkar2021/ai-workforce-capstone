# # ============================================================
# Project: AI Workforce Transformation Capstone
# Script: 05_eda_adoption.py
# Author: Jeet Kar
# Purpose:
#   - Analyze AI adoption by industry
#   - Generate bar chart visualization
# ============================================================


import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("./data/cleaned/ai_company_adoption_cleaned.csv")

industry_avg = (
    df.groupby("industry")["ai_adoption_rate"]
    .mean()
    .sort_values(ascending=False)
)

print(industry_avg)

plt.figure(figsize=(10, 6))
industry_avg.plot(kind="bar")
plt.title("Average AI Adoption Rate by Industry")
plt.xlabel("Industry")
plt.ylabel("AI Adoption Rate")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()