# 🚢 Titanic Data Explorer Dashboard

## Purpose
This project is an interactive Streamlit dashboard built for Exploratory Data Analysis (EDA) of the classic Titanic dataset. The goal is to provide an easy-to-use interface where users can explore passenger demographics, filter data dynamically, and uncover survival patterns.

## Features
- **Data Cleaning:** Handled missing values, duplicates, and outliers (using the IQR method) in the raw dataset.
- **Sidebar Filters:** Dynamically filter by Passenger Class and Sex.
- **Key Metrics:** Real-time calculations of Total Passengers, Survival Rate, and Average Age based on filters.
- **Dynamic Charts:** Interactive Count Plots, Histograms, and Scatter Plots.

## Tech Stack
- **Python**
- **Streamlit:** For the web application framework.
- **Pandas:** For data manipulation.
- **Matplotlib & Seaborn:** For visualizations.

## How to Run Locally
1. Install dependencies: `pip install -r requirements.txt`
2. Run the app: `streamlit run app.py`
