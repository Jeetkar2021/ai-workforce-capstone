# ============================================================
# Project: AI Workforce Transformation Capstone
# Script: 09_ml_model.py
# Author: Jeet Kar
# Purpose:
#   - Train Linear Regression model
#   - Predict productivity change
#   - Evaluate MAE and R²
# ============================================================

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

print("Loading cleaned dataset...")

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

print("Splitting train/test data...")

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training model...")

model = LinearRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("Model training complete!")
print("MAE:", mae)
print("R² Score:", r2)