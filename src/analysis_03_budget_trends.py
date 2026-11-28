"""
Analysis 03: Tourism Budget Trends
Analyzes changes in government tourism funding across financial years and budget classes.
"""
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("output/analysis/analysis_03_budget_trends", exist_ok=True)

df_budget = pd.read_csv("output/data/cleaned/tourism_budget_expenditure.csv")

# Filter Plan and Non-Plan
df_plan = df_budget[df_budget["budget_category"] == "Plan (Ayojana)"].copy()
df_nonplan = df_budget[df_budget["budget_category"] == "Non-Plan (Ayojana Bhinn)"].copy()
df_promo = df_budget[df_budget["budget_category"] == "Promotion & Marketing"].copy()

# Add crore conversions for readability
for df in [df_plan, df_nonplan, df_promo]:
    df["be_crore"] = (df["budget_estimate_lakh"] / 100.0).round(2)
    df["re_crore"] = (df["revised_estimate_lakh"] / 100.0).round(2)
    df["exp_crore"] = (df["actual_expenditure_lakh"] / 100.0).round(2)

df_summary = pd.concat([df_plan, df_nonplan, df_promo])
df_summary.to_csv("output/analysis/analysis_03_budget_trends/analysis_03_budget_trends.csv", index=False)

# Visualization: Plan Budget Estimates vs Actual Expenditure (Crores)
years = df_plan["financial_year"].tolist()
be_vals = df_plan["be_crore"].tolist()
exp_vals = df_plan["exp_crore"].tolist()

x = np.arange(len(years))
width = 0.35

plt.figure(figsize=(12, 6))
plt.bar(x - width/2, be_vals, width, label='Budget Estimate (₹ Crore)', color='#1f77b4', edgecolor='black', alpha=0.9)
plt.bar(x + width/2, exp_vals, width, label='Actual Expenditure (₹ Crore)', color='#2ca02c', edgecolor='black', alpha=0.9)

plt.title("Rajasthan Tourism Plan Budget: Allocation vs Expenditure (2020-21 to 2025-26)", fontsize=13, fontweight='bold', pad=15)
plt.xlabel("Financial Year", fontsize=11)
plt.ylabel("Amount (₹ in Crore)", fontsize=11)
plt.xticks(x, years, fontsize=10)
plt.grid(True, linestyle=':', alpha=0.6, axis='y')
plt.legend(frameon=True, facecolor='white', loc='upper left')

# Annotations
plt.annotate('*2025-26 Exp is provisional\n(up to Dec 2025)', xy=(5 + width/2, exp_vals[5]), xytext=(4.3, 200),
             arrowprops=dict(facecolor='black', arrowstyle='->', lw=1.2), fontsize=9, fontweight='bold')

for i in range(len(years)):
    plt.text(i - width/2, be_vals[i] + 5, f"{be_vals[i]:.1f}", ha='center', va='bottom', fontsize=8, fontweight='bold')
    plt.text(i + width/2, exp_vals[i] + 5, f"{exp_vals[i]:.1f}", ha='center', va='bottom', fontsize=8, fontweight='bold')

plt.tight_layout()
plt.savefig("output/analysis/analysis_03_budget_trends/analysis_03_budget_trends.png", dpi=300)
plt.close()

# Findings Text
findings = f"""ANALYSIS 03: TOURISM BUDGET TRENDS FINDINGS
============================================

1. Plan Budget Trends (Development & Capital Works):
   - Dramatic Expansion: Plan budget allocations expanded sharply from ₹120.76 crore in 2020-21 to a peak of ₹517.06 crore in 2025-26, representing a more than fourfold increase in state funding priority for tourism infrastructure and promotion.
   - Peak Allocation: FY 2025-26 recorded the highest budget estimate at ₹51,705.97 lakh (₹517.06 crore), driven by Special Assistance to States for Capital Investment (SASCI) capital outlays and RTICF funds.
   - Peak Actual Spending: FY 2023-24 recorded the highest completed actual expenditure at ₹28,312.15 lakh (₹283.12 crore), compared to ₹48.45 crore in 2020-21.

2. Non-Plan Budget Trends (Establishment & Operational Costs):
   - Non-plan budget exhibits steady, inflationary growth: rising from ₹15.51 crore (expenditure ₹12.63 crore) in 2020-21 to ₹20.95 crore (BE) in 2025-26.
   - Establishment spending is dominated by salaries (संवेतन), which accounted for ₹15.84 crore out of ₹18.17 crore total non-plan expenditure in 2024-25 (87.2% of establishment outlay).

3. Budget Revision Volatility:
   - In FY 2024-25, the Plan Budget Estimate of ₹416.53 crore was sharply slashed at Revised Estimate (RE) stage to ₹224.43 crore (-46.1% downward revision), against which actual expenditure reached ₹125.46 crore.
   - Similar revision compression occurred in FY 2021-22 (BE ₹456.44 crore reduced to RE ₹197.79 crore).

4. Analytical Limitations:
   - FY 2025-26 actual expenditure reflects only 9 months (April 1 to December 31, 2025: ₹78.39 crore against ₹517.06 crore BE). It must not be compared directly to 12-month full-year totals without acknowledging the cutoff.
"""

with open("output/analysis/analysis_03_budget_trends/analysis_03_findings.txt", "w", encoding="utf-8") as f:
    f.write(findings)

print("Analysis 03 finished successfully.")
