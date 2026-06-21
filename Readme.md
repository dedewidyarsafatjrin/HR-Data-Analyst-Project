# Employee Performance & HR Data Analysis

An end-to-end data analysis project using Python to evaluate employee performance metrics, identify training needs, and visualize department distributions.

## 📊 Business Problem
Managing employee performance tracking manually can be time-consuming for HR departments. This project automates the process of identifying underperforming employees who require immediate training and provides a visual breakdown of department demographics.

## 🛠️ Tech Stack & Libraries
* **Python 3** - Core programming logic
* **Pandas** - Data ingestion, cleaning, and filtering
* **Matplotlib** - Data visualization and chart generation

## 📂 Project Structure
* `dataku.csv` - The raw HR dataset containing employee profiles and performance scores.
* `analisis_hr.py` - The main Python script handling data manipulation and analysis.
* `grafik_performa.png` - Automatically generated bar chart showcasing employee performance against the company's minimum threshold.

## 🔍 Key Insights & Output
1. **Performance Evaluation**: The average employee performance score is **76.7**.
2. **Training Identification**: Automatically filtered and flagged employees scoring below the threshold (70):
   * Budi (Sales) - Score: 60
   * Fani (Tech) - Score: 55
3. **Automated Visualization**: Generated a high-resolution bar chart (`grafik_performa.png`) with a clear red-dashed line indicating the minimum performance limit for quick HR decision-making.