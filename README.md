# 🌍 Global Carbon Emission Analysis using AWS, SQL, and Python

## 🧠 Overview
This project analyzes global CO₂ emissions data to identify key contributors, trends, and sustainability insights using **Python**, **SQL**, and **AWS S3**.  
It demonstrates an end-to-end beginner-friendly data analysis workflow suitable for roles like **TCS Data Analyst**.

---

## 🧰 Tech Stack
| Tool | Purpose |
|------|----------|
| **Python (Pandas, Matplotlib)** | Data cleaning, transformation, visualization |
| **SQL (SQLite)** | Querying and data analysis |
| **AWS S3** | Cloud storage for datasets |
| **Git & GitHub** | Version control and collaboration |

---

## 📊 Project Workflow
1. **Data Source:** Our World in Data CO₂ emissions dataset  
   [Link](https://ourworldindata.org/co2-and-greenhouse-gas-emissions)

2. **Data Cleaning (`data_cleaning.py`):**
   - Removes missing values
   - Filters data from 2000 onwards
   - Adds a new `co2_per_capita` metric

3. **SQL Analysis (`analysis_sqlite.py`):**
   - Loads data into SQLite
   - Identifies top CO₂ emitters
   - Computes average CO₂ per capita

4. **Visualization (`visualization.py`):**
   - Global emission trend line chart
   - Bar chart of top emitters in 2020

5. **AWS Integration (`aws_integration.py`):**
   - Optional script to store/retrieve data from AWS S3

---

## 📈 Key Insights
- Global CO₂ emissions have increased significantly since 2000.  
- China, USA, and India are consistently the top emitters.  
- Normalizing by population (CO₂ per capita) provides a fairer comparison across countries.  

---

## 🚀 Future Enhancements
- Automate daily data updates using AWS Lambda  
- Build a Streamlit dashboard for interactive visualization  
- Store data in AWS Athena instead of SQLite  

---

## 📂 Folder Structure
global-carbon-emission-analysis/
├── data/
│ ├── co2_emissions.csv
│ ├── co2_emissions_cleaned.csv
│ ├── top_countries_2020.csv
│ └── top_avg_per_capita.csv
├── scripts/
│ ├── data_cleaning.py
│ ├── analysis_sqlite.py
│ ├── visualization.py
│ └── aws_integration.py
├── visuals/
│ ├── co2_trends.png
│ └── top_countries.png
└── README.md