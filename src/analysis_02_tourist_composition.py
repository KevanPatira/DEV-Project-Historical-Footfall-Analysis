"""
Analysis 02: Domestic vs Foreign Tourist Composition
Evaluates the structural composition of tourist demand over time and by month.
"""
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("output/analysis/analysis_02_tourist_composition", exist_ok=True)

df_hist = pd.read_csv("output/data/cleaned/tourist_arrivals.csv")
df_monthly = pd.read_csv("output/data/cleaned/tourist_arrivals_monthly.csv")

# 1. Structural Shares over key historical periods
key_years = [1971, 1980, 1990, 2000, 2010, 2019, 2020, 2021, 2022, 2023, 2024, 2025]
df_comp = df_hist[df_hist["year"].isin(key_years)][[
    "year", "domestic_tourists", "foreign_tourists", "total_tourists",
    "domestic_share_pct", "foreign_share_pct"
]].copy()

df_comp.to_csv("output/analysis/analysis_02_tourist_composition/analysis_02_tourist_composition.csv", index=False)

# Monthly composition 2025
df_monthly["domestic_share_pct"] = (df_monthly["domestic_2025"] / df_monthly["total_2025"] * 100).round(2)
df_monthly["foreign_share_pct"] = (df_monthly["foreign_2025"] / df_monthly["total_2025"] * 100).round(2)

# Visualization
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

# Plot 1: 2025 Total Share (Pie)
labels = ['Domestic Tourists\n(99.24%)', 'Foreign Tourists\n(0.76%)']
sizes = [df_hist.loc[df_hist["year"] == 2025, "domestic_tourists"].values[0],
         df_hist.loc[df_hist["year"] == 2025, "foreign_tourists"].values[0]]
colors = ['#2b5c8f', '#d95f02']
explode = (0, 0.15)
ax1.pie(sizes, explode=explode, labels=labels, colors=colors, autopct='%1.2f%%',
        startangle=140, textprops={'fontsize': 11, 'fontweight': 'bold'})
ax1.set_title("Tourist Composition in Rajasthan (2025)", fontsize=13, fontweight='bold')

# Plot 2: Foreign Tourist Arrivals Monthly Seasonality in 2025 (in Thousands)
months_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
ax2.bar(months_order, df_monthly["foreign_2025"] / 1000, color='#d95f02', alpha=0.85, edgecolor='black')
ax2.plot(months_order, df_monthly["foreign_2024"] / 1000, color='navy', marker='o', linewidth=2, label='2024 Baseline')
ax2.set_title("Foreign Tourist Inflow Seasonality (2024 vs 2025)", fontsize=13, fontweight='bold')
ax2.set_xlabel("Month", fontsize=11)
ax2.set_ylabel("Foreign Tourists (in Thousands)", fontsize=11)
ax2.grid(True, linestyle=':', alpha=0.6)
ax2.legend()

plt.tight_layout()
plt.savefig("output/analysis/analysis_02_tourist_composition/analysis_02_tourist_composition.png", dpi=300)
plt.close()

# Findings Text
dom_share_2025 = df_hist.loc[df_hist["year"] == 2025, "domestic_share_pct"].values[0]
for_share_2025 = df_hist.loc[df_hist["year"] == 2025, "foreign_share_pct"].values[0]
dom_share_2019 = df_hist.loc[df_hist["year"] == 2019, "domestic_share_pct"].values[0]
for_share_2019 = df_hist.loc[df_hist["year"] == 2019, "foreign_share_pct"].values[0]
peak_foreign_month = df_monthly.loc[df_monthly["foreign_2025"].idxmax(), "month"]
low_foreign_month = df_monthly.loc[df_monthly["foreign_2025"].idxmin(), "month"]

findings = f"""ANALYSIS 02: DOMESTIC VS FOREIGN TOURIST COMPOSITION FINDINGS
==================================================================

1. Structural Dominance of Domestic Tourism:
   - Domestic tourism constitutes the overwhelming bulk of Rajasthan's tourism volume, accounting for {dom_share_2025}% (25.25 crore) of all visits in 2025.
   - Foreign tourists accounted for {for_share_2025}% (19.45 lakh) of total visits in 2025.

2. Long-term Structural Realignment:
   - In 1990, foreign visitors comprised 10.06% of total tourist visits in Rajasthan.
   - In 2019 (pre-pandemic), foreign share stood at {for_share_2019}% (16.06 lakh out of 5.38 crore).
   - In the post-pandemic recovery era, while foreign tourist volumes rebounded in absolute terms (from 34,806 in 2021 to 19.45 lakh in 2025), their relative share compressed to under 1% due to the explosive surge in domestic religious, leisure, and weekend travel.

3. Divergent Seasonal Dynamics:
   - Foreign Tourism Seasonality: Exhibits extreme seasonal concentration. The peak arrival window occurs during the winter months (November to March). March recorded the highest foreign arrival count (2,80,691 visits), followed by February (2,77,272) and November (2,54,107). Arrivals drop to a minimum in June ({df_monthly.loc[df_monthly['month']=='June','foreign_2025'].values[0]:,} visits) due to harsh summer heat.
   - Domestic Tourism Seasonality: Driven by pilgrim calendars, school holidays, and monsoon leisure. Peak domestic travel occurs in December (3.08 crore) and July (2.98 crore).

4. Analytical Limitations:
   - Economic yield per tourist is not captured in volume data. Foreign tourists typically have higher average daily expenditure and longer length of stay than domestic excursionists.
"""

with open("output/analysis/analysis_02_tourist_composition/analysis_02_findings.txt", "w", encoding="utf-8") as f:
    f.write(findings)

print("Analysis 02 finished successfully.")
