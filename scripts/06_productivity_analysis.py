# ==========================================================
# Script: 05_eda_adoption.py
# Purpose: Analyze AI adoption rate across industries
# Author: Jeet Kar
# Project: AI Workforce Capstone
# ==========================================================

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("./data/cleaned/ai_company_adoption_cleaned.csv")

plt.figure(figsize=(8, 5))
plt.scatter(df["ai_adoption_rate"], df["productivity_change_percent"], alpha=0.3)

plt.title("AI Adoption vs Productivity Change")
plt.xlabel("AI Adoption Rate")
plt.ylabel("Productivity Change %")
plt.show()