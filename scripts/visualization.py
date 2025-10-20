"""
visualization.py
----------------
This script visualizes CO2 emission trends and top emitters using Matplotlib.
"""

import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned data
df = pd.read_csv('../data/co2_emissions_cleaned.csv')

# Global CO₂ emissions over time
trend = df.groupby('year')['co2'].sum().reset_index()

plt.figure(figsize=(10, 6))
plt.plot(trend['year'], trend['co2'], marker='o')
plt.title('🌍 Global CO₂ Emissions Over Time (2000–2020)', fontsize=14)
plt.xlabel('Year')
plt.ylabel('CO₂ Emissions (million tonnes)')
plt.grid(True)
plt.tight_layout()
plt.savefig('../visuals/co2_trends.png')
plt.close()

# Top 10 emitters in 2020
top_emitters = df[df['year'] == 2020].groupby('country')['co2'].sum().nlargest(10)

plt.figure(figsize=(10, 6))
top_emitters.plot(kind='bar', color='skyblue')
plt.title('🔥 Top 10 CO₂ Emitting Countries (2020)', fontsize=14)
plt.ylabel('CO₂ Emissions (million tonnes)')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('../visuals/top_countries.png')
plt.close()

print("✅ Visualizations saved in ../visuals/")
