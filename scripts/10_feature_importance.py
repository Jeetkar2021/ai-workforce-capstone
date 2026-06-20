# ==========================================================
# Script: 05_eda_adoption.py
# Purpose: Analyze AI adoption rate across industries
# Author: Jeet Kar
# Project: AI Workforce Capstone
# ==========================================================

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

df = pd.read_csv("./data/cleaned/ai_company_adoption_cleaned.csv")

features = [
    "ai_adoption_rate",
    "ai_maturity_score",
    "ai_budget_percentage",
    "employee_satisfaction_score",
    "task_automation_rate"
]

target = "productivity_change_percent"

X = df[features]
y = df[target]

model = LinearRegression()
model.fit(X, y)

importance = pd.Series(model.coef_, index=features)
importance = importance.sort_values()

print(importance)

plt.figure(figsize=(8,5))
importance.plot(kind="barh")
plt.title("Feature Importance for Productivity Prediction")
plt.xlabel("Coefficient Weight")
plt.tight_layout()
plt.show()