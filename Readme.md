# HR Analytics: Employee Attrition & Retention Analysis

## 📌 Project Overview
This project aims to analyze the key factors driving employee turnover (*Employee Attrition*) within the organization[cite: 1, 2]. By combining insights from **Organizational Psychology** and **Data Analytics**, this study provides actionable strategic recommendations for Human Resources (HR) teams to mitigate turnover rates and optimize talent retention[cite: 1, 2].

## 🛠️ Tech Stack & Data Cleaning
* **Programming Language:** Python[cite: 1, 2]
* **Libraries:** Pandas, Seaborn, Matplotlib[cite: 1, 2]
* **Data Cleaning:** Handled specific CSV semicolon delimiters (`sep=';'`)[cite: 1, 2] and cleaned column headers (mapping *CamelCase* to proper spacing) to ensure seamless and valid data integration within Python.

---

## 📊 Key Findings & Data Analysis

### 1. The Impact of Business Travel on Employee Attrition
Based on the data visualization generated via our Python script, several clear workplace behavior patterns emerged[cite: 1]:

* **'Travel_Rarely' Segment Dominates:** The vast majority of the workforce falls into this category[cite: 1, 2]. While it represents the highest absolute number of resignations, this is simply due to the large baseline population size of this group within the company[cite: 1, 2].
* **'Travel_Frequently' Segment - High Risk:** Proportionally, employees who travel frequently for business exhibit a significantly higher attrition rate (indicated by the orange bar) compared to other groups[cite: 1, 2]. This strongly suggests a correlation between high-mobility workloads and employee burnout or dissatisfaction[cite: 1, 2].
* **'Non-Travel' Segment - Most Stable:** Employees with no business travel requirements demonstrate the highest organizational loyalty, showing a very minimal attrition rate[cite: 1, 2].

---

## 💡 Strategic Recommendations for Human Resources (HR)
To proactively address these findings, the HR department is recommended to implement the following policies[cite: 1]:

1. **Burnout Evaluation for High-Travel Roles:** Conduct regular pulse surveys and mental well-being checks specifically tailored for the **Travel_Frequently** segment[cite: 1, 2].
2. **Flexible Insentives & Work Schedules:** Provide competitive travel allowances or offer a *Remote Work / Compensatory Rest Day* policy immediately after an employee completes extended business travel[cite: 1, 2].
3. **Work-Life Balance Programs:** Design tailored corporate wellness programs that focus on stress management for high-mobility departments[cite: 1, 2].

---

## 💻 How to Run the Script
Ensure you have pandas, seaborn, and matplotlib installed in your environment, then run[cite: 1, 2]:
```python
import pandas as pd
df = pd.read_csv("general_data.csv", sep=';')
# Paste your Seaborn visualization code here
