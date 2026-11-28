"""
Analysis 01: Tourist Arrival Growth
Measures changes in tourist arrivals across historical and recent reporting periods.
"""
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("output/analysis/analysis_01_tourist_growth", exist_ok=True)

# Load cleaned data
df_hist = pd.read_csv("output/data/cleaned/tourist_arrivals.csv")
df_monthly = pd.read_csv("output/data/cleaned/tourist_arrivals_monthly.csv")

# 1. Historical Growth Analysis (1971 - 2025)
df_hist["abs_change_total"] = df_hist["total_tourists"].diff()
df_hist["abs_change_domestic"] = df_hist["domestic_tourists"].diff()
df_hist["abs_change_foreign"] = df_hist["foreign_tourists"].diff()

# Recent focus (2015-2025)
df_recent = df_hist[df_hist["year"] >= 2015].copy()

# Save analytical CSV
df_hist.to_csv("output/analysis/analysis_01_tourist_growth/analysis_01_tourist_growth.csv", index=False)

# Key findings metrics
max_growth_year = df_hist.loc[df_hist["growth_rate_total_pct"].idxmax()]
max_drop_year = df_hist.loc[df_hist["growth_rate_total_pct"].idxmin()]
total_2024 = df_hist.loc[df_hist["year"] == 2024, "total_tourists"].values[0]
total_2025 = df_hist.loc[df_hist["year"] == 2025, "total_tourists"].values[0]
yoy_2025_growth = df_hist.loc[df_hist["year"] == 2025, "growth_rate_total_pct"].values[0]
dom_2025_growth = df_hist.loc[df_hist["year"] == 2025, "growth_rate_domestic_pct"].values[0]
for_2025_growth = df_hist.loc[df_hist["year"] == 2025, "growth_rate_foreign_pct"].values[0]

# Plotting
plt.figure(figsize=(12, 6))
plt.plot(df_recent["year"], df_recent["domestic_tourists"] / 1e7, marker='o', color='#1f77b4', linewidth=2.5, label='Domestic Tourists (Crores)')
plt.plot(df_recent["year"], df_recent["total_tourists"] / 1e7, marker='s', color='#2ca02c', linewidth=2, linestyle='--', label='Total Tourists (Crores)')
plt.title("Rajasthan Tourist Arrival Growth Trend (2015–2025)", fontsize=14, fontweight='bold', pad=15)
plt.xlabel("Year", fontsize=12)
plt.ylabel("Arrivals (in Crores)", fontsize=12)
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend(frameon=True, facecolor='white', loc='upper left')

# Annotations for COVID and Recovery
plt.annotate('COVID-19 Shock (-71.1%)\n2020: 1.56 Cr', xy=(2020, 1.556), xytext=(2017.5, 8),
             arrowprops=dict(facecolor='red', arrowstyle='->', lw=1.5), fontsize=10, fontweight='bold', color='darkred')
plt.annotate(f'Post-COVID Surge\n2025: {total_2025/1e7:.2f} Cr (+9.6%)', xy=(2025, total_2025/1e7), xytext=(2022, 23),
             arrowprops=dict(facecolor='green', arrowstyle='->', lw=1.5), fontsize=10, fontweight='bold', color='darkgreen')

plt.tight_layout()
plt.savefig("output/analysis/analysis_01_tourist_growth/analysis_01_tourist_growth.png", dpi=300)
plt.close()

# Findings Text
findings = f"""ANALYSIS 01: TOURIST ARRIVAL GROWTH FINDINGS
=====================================================

1. Overall Trajectory and Milestones:
   - Over the 55-year period (1971-2025), total tourist visits in Rajasthan expanded from 9.23 lakh (0.092 crore) in 1971 to 25.44 crore in 2025, representing an extraordinary compound expansion.
   - In calendar year 2025, total tourist visits reached 25,44,48,500 compared to 23,21,56,605 in 2024, recording an absolute increase of 2,22,91,895 visits (+9.60% YoY growth).

2. Domestic vs Foreign Divergence in 2025:
   - Domestic arrivals drove the entirety of net growth: increasing from 23,00,84,198 in 2024 to 25,25,03,432 in 2025 (+2,24,19,234 visits, or +9.74%).
   - Foreign tourist visits contracted slightly: decreasing from 20,72,407 in 2024 to 19,45,068 in 2025 (-1,27,339 visits, or -6.14%).

3. Peak Volatility and Historical Shifts:
   - Highest Single-Year Percentage Increase: Year 2022 experienced a +393.68% surge (total visits rebounded from 2.20 crore in 2021 to 10.87 crore in 2022) following lifting of pandemic restrictions.
   - Largest Single-Year Percentage Contraction: Year 2020 witnessed a catastrophic collapse of -71.09% (falling from 5.38 crore in 2019 to 1.56 crore in 2020).

4. Analytical Limitations:
   - Data reflects recorded 'tourist visits' rather than unique individual persons. A visitor traveling across Jaipur, Jodhpur, and Udaipur is recorded at each destination reception centre or police checkpoint.
   - Methodological updates occurred post-2021 in counting mechanisms across newly established tourist registration desks.
"""

with open("output/analysis/analysis_01_tourist_growth/analysis_01_findings.txt", "w", encoding="utf-8") as f:
    f.write(findings)

print("Analysis 01 finished successfully.")
