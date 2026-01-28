# HR_analysis_python_powerBi_tableau

## Summary
This project focuses on analyzing employee attrition using HR data to uncover trends across departments, demographics, compensation, and job roles. The dashboard provides actionable insights to help reduce attrition and improve employee retention strategies.

## Problem Statements
- The organization is experiencing a 16.12% employee attrition rate, which impacts productivity and increases hiring and training costs.
- Employee turnover varies significantly across departments, age groups, salary levels, education backgrounds, and job roles.
- There is a need to identify high-risk employee segments contributing most to attrition.
- HR teams lack a centralized, visual view to monitor attrition trends and key workforce KPIs.
- This project aims to analyze HR data and provide actionable, data-driven insights to support employee retention and workforce planning.

## Dataset
I have used excelworkbook HR data

## Tools
Python- libraries: pandas, numpy, sqlite3 / SQLAlchemy, os / logging / time
Database- SQLite
Data Visualization- Matplotlib and Seaborn
statistical analysis- SciPy (scipy.stats)
Analytical Tools- Power BI and Tableau

## Methods
Data Loading / Ingestion
Database Creation: SQLite database (hr.db)
Data Cleaning & Preparation: check missing values, outliers, duplicated rows and created calculated columns
Exploratory Data Analysis (EDA)
Business Insights & Visualization: bar chart, count plot, donut chart, pie chart, 
Statistical Analysis: chi_squared test
Documentation & Logging: logging for ingestion, cleaning, and processing

## Key Insights
- The organization has an overall attrition rate of 16.12%, indicating moderate but impactful employee turnover.
- R&D and Sales departments contribute the highest share of attrition, while HR has the lowest.
- Employees in the 26–35 age group show the highest attrition, suggesting higher job-switching behavior at early–mid career stages.
- Low-wage employees account for more than half of total attrition, highlighting compensation as a major factor.
- Employees with Bachelor’s degrees and  Master's degree are most likely to leave, possibly due to higher market demand and more external opportunities.
- Attrition is higher among male employees, though this aligns with overall workforce distribution.
- Job roles such as Laboratory Technician, Sales Executive, and Research Scientist show increased attrition linked to lower job satisfaction.

## conclusion
- The analysis shows a 16.12% attrition rate, indicating a significant impact on workforce stability.
- Attrition is highest among employees aged 26–35, low-wage groups, and within R&D and Sales departments.
- Compensation and job satisfaction emerge as key drivers of employee turnover.
- The dashboard helps identify high-risk employee segments through data visualization.
- These insights support data-driven HR strategies to improve retention and workforce planning.
- Early-career employees need better onboarding, mentoring, and growth paths to reduce early exits.
