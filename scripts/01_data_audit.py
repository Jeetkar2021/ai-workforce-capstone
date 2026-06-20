# ==========================================================
# Script: 05_eda_adoption.py
# Purpose: Analyze AI adoption rate across industries
# Author: Jeet Kar
# Project: AI Workforce Capstone
# ==========================================================


import pandas as pd
import os

data_path = r"./data/raw"

files = [
    "ai_company_adoption.csv",
    "ai_economy_pulse_master.csv",
    "ai_stocks_macro_daily.csv",
    "ai_worker_burnout_attrition_2026.csv",
    "ai_workforce_displacement_global_2020_2026.csv",
    "global_ai_workforce_automation_2015_2025.csv"
]

for file in files:
    full_path = os.path.join(data_path, file)

    print("=" * 80)
    print("Processing:", file)

    df = pd.read_csv(full_path)

    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])
    print("Missing values:", df.isnull().sum().sum())