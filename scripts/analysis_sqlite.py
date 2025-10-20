"""
analysis_sqlite.py
------------------
This script loads the cleaned dataset into a SQLite database
and performs SQL queries for analysis.
"""

import sqlite3
import pandas as pd

# Load cleaned data
df = pd.read_csv('../data/co2_emissions_cleaned.csv')

# Create SQLite database
conn = sqlite3.connect('../data/co2_analysis.db')
df.to_sql('emissions', conn, if_exists='replace', index=False)

# Top 10 CO₂ emitting countries in 2020
query_top_emitters = """
SELECT country, SUM(co2) AS total_co2
FROM emissions
WHERE year = 2020
GROUP BY country
ORDER BY total_co2 DESC
LIMIT 10;
"""
top_emitters = pd.read_sql_query(query_top_emitters, conn)
top_emitters.to_csv('../data/top_countries_2020.csv', index=False)

print("✅ Top 10 CO₂ emitters (2020):")
print(top_emitters)

# Average CO₂ per capita per region (example query)
query_avg_per_capita = """
SELECT country, AVG(co2_per_capita) AS avg_co2_per_capita
FROM emissions
GROUP BY country
ORDER BY avg_co2_per_capita DESC
LIMIT 10;
"""
avg_per_capita = pd.read_sql_query(query_avg_per_capita, conn)
avg_per_capita.to_csv('../data/top_avg_per_capita.csv', index=False)

print("\n✅ Top 10 countries by average CO₂ per capita:")
print(avg_per_capita)

conn.close()
