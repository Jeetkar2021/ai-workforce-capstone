# AI Workforce Transformation Capstone Documentation

## Project Overview

This capstone project analyzes the impact of Artificial Intelligence (AI) adoption on workforce productivity, employment transformation, and business performance across industries.

The project uses Python, Machine Learning, and Business Intelligence tools to identify patterns and predictive insights from enterprise AI adoption datasets.

---

## Dataset Information

### Primary Dataset

**File:** `ai_company_adoption.csv`

### Dataset Statistics

* Total Rows: 150,000
* Total Columns: 44
* Industries Covered: 9
* Timeline: 2015–2026

### Supporting Datasets

* ai_economy_pulse_master.csv
* ai_stocks_macro_daily.csv
* ai_worker_burnout_attrition_2026.csv
* ai_workforce_displacement_global_2020_2026.csv
* global_ai_workforce_automation_2015_2025.csv

---

## Tech Stack

* Python
* VS Code
* Pandas
* Matplotlib
* Scikit-learn
* GitHub
* Power BI

---

## Project Workflow

Raw Data
↓
Data Audit
↓
Data Selection
↓
Feature Engineering
↓
Data Cleaning
↓
Exploratory Data Analysis
↓
Machine Learning
↓
Business Insights

---

## Script Documentation

### 01_data_audit.py

Purpose:

* Load raw CSV files
* Validate dataset shape
* Check missing values

---

### 02_data_selection.py

Purpose:

* Identify numerical columns
* Identify categorical columns
* Select relevant features

---

### 03_feature_engineering.py

Purpose:
Created custom feature:

```python
net_job_impact = jobs_created - jobs_displaced
```

---

### 04_data_cleaning.py

Purpose:

* Remove duplicates
* Handle null values
* Save cleaned dataset

---

### 05_eda_adoption.py

Purpose:
Analyze AI adoption across industries.

---

### 06_productivity_analysis.py

Purpose:
Analyze relationship between:

* AI adoption
* Productivity change

---

### 07_job_impact.py

Purpose:
Analyze:

* Jobs created
* Jobs displaced
* Net impact

---

### 08_correlation_analysis.py

Purpose:
Generate correlation matrix and heatmap.

---

### 09_ml_model.py

Purpose:
Train Linear Regression model to predict productivity.

Metrics:

* MAE
* R²

---

### 10_feature_importance.py

Purpose:
Identify strongest productivity drivers.

---

### 11_final_summary.py

Purpose:
Generate executive business summary.

---

## Key Findings

* Average AI Adoption Rate: 36.41%
* Average Productivity Gain: 9.27%
* Net Job Impact: +6.51
* AI Adoption ↔ Productivity Correlation: 0.675
* ML Model R²: 0.578

---

## Key Insight

AI maturity has greater influence on productivity than AI budget allocation.

---

## Business Recommendations

* Improve AI governance
* Increase AI maturity
* Reskill workforce
* Automate repetitive tasks strategically
