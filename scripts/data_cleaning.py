"""
data_cleaning.py
----------------
This script cleans and preprocesses the CO2 emissions dataset.
"""

import pandas as pd

# Load dataset
df = pd.read_csv('../data/co2_emissions.csv')

# Select relevant columns
df = df[['country', 'year', 'co2', 'population', 'gdp']]

exclude = ['World', 'Asia', 'Europe', 'Africa', 'North America', 'South America', 'Oceania']
df = df[~df['country'].isin(exclude)]

# Drop rows with missing values
df = df.dropna(subset=['co2', 'population', 'gdp'])

# Filter for years >= 2000
df = df[df['year'] >= 2000]

# Create new feature: CO2 per capita
df['co2_per_capita'] = df['co2'] / df['population']

# Save cleaned data
df.to_csv('../data/co2_emissions_cleaned.csv', index=False)

print("✅ Data cleaned and saved successfully at ../data/co2_emissions_cleaned.csv")
