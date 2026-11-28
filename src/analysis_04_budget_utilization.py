"""
Analysis 04: Budget Utilization and Expenditure
Evaluates utilization rates against Revised Estimates and original Budget Estimates.
"""
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("output/analysis/analysis_04_budget_utilization", exist_ok=True)

df_budget = pd.read_csv("output/data/cleaned/tourism_budget_expenditure.csv")
df_schemes = pd.read_csv("output/data/cleaned/tourism_schemes_budget.csv")

# 1. Utilization across Plan and Non-Plan
df_plan = df_budget[df_budget["budget_category"] == "Plan (Ayojana)"].copy()
df_nonplan = df_budget[df_budget["budget_category"] == "Non-Plan (Ayojana Bhinn)"].copy()

# 2. Scheme-level utilization in 2024-25 (completed financial year)
df_valid_schemes = df_schemes[df_schemes["re_2024_25_lakh"] >= 50.0].copy()
df_valid_schemes = df_valid_schemes.sort_values(by="utilization_2024_25_re_pct", ascending=False)

df_valid_schemes.to_csv("output/analysis/analysis_04_budget_utilization/analysis_04_budget_utilization.csv", index=False)

# Visualization: Plan vs Non-Plan Utilization against Revised Estimate (RE)
years_completed = ["2020-21", "2021-22", "2022-23", "2023-24", "2024-25"]
plan_re_util = df_plan[df_plan["financial_year"].isin(years_completed)]["utilization_re_pct"].tolist()
nonplan_re_util = df_nonplan[df_nonplan["financial_year"].isin(years_completed)]["utilization_re_pct"].tolist()

x = np.arange(len(years_completed))
width = 0.35

plt.figure(figsize=(11, 5.5))
plt.bar(x - width/2, plan_re_util, width, label='Plan Budget Utilization (% of RE)', color='#377eb8', edgecolor='black')
plt.bar(x + width/2, nonplan_re_util, width, label='Non-Plan Utilization (% of RE)', color='#4daf4a', edgecolor='black')

plt.axhline(100, color='red', linestyle='--', linewidth=1, label='100% Target Benchmark')
plt.title("Budget Utilization Efficiency: Plan vs Non-Plan (2020-21 to 2024-25)", fontsize=13, fontweight='bold', pad=15)
plt.xlabel("Financial Year", fontsize=11)
plt.ylabel("Utilization Percentage (%)", fontsize=11)
plt.xticks(x, years_completed, fontsize=10)
plt.ylim(0, 120)
plt.grid(True, linestyle=':', alpha=0.6, axis='y')
plt.legend(frameon=True, facecolor='white', loc='lower right')

for i in range(len(years_completed)):
    plt.text(i - width/2, plan_re_util[i] + 2, f"{plan_re_util[i]:.1f}%", ha='center', va='bottom', fontsize=8, fontweight='bold')
    plt.text(i + width/2, nonplan_re_util[i] + 2, f"{nonplan_re_util[i]:.1f}%", ha='center', va='bottom', fontsize=8, fontweight='bold')

plt.tight_layout()
plt.savefig("output/analysis/analysis_04_budget_utilization/analysis_04_budget_utilization.png", dpi=300)
plt.close()

# Findings Text
findings = f"""ANALYSIS 04: BUDGET UTILIZATION AND EXPENDITURE FINDINGS
=========================================================

1. Divergence between Plan and Non-Plan Utilization:
   - Non-Plan Budget Utilization is exceptionally consistent and high, averaging 95.2% to 99.4% of Revised Estimates across all five completed financial years (2020-21: 95.56%, 2021-22: 95.05%, 2022-23: 99.39%, 2023-24: 95.94%, 2024-25: 95.20%). This reflects predictable committed expenditures (salaries, office operations, and maintenance).
   - Plan Budget Utilization exhibits substantial volatility and persistent under-utilization against original Budget Estimates (BE):
     * In 2024-25, actual expenditure reached ₹125.46 crore, representing only 30.12% utilization against original BE (₹416.53 crore) and 55.92% against Revised Estimates (₹224.43 crore).
     * In 2023-24, utilization was higher at 63.22% of BE and 68.21% of RE.
     * Peak Plan utilization occurred in 2022-23 at 110.74% of BE and 89.05% of RE (expenditure ₹272.56 crore against RE ₹306.06 crore).

2. Scheme-Level Utilization Disparities (FY 2024-25):
   - High-Utilization Schemes:
     * Assistance to RTDC: ₹197.91 lakh spent against ₹197.91 lakh RE (100.0% utilization).
     * Food Craft Institute Assistance: ₹157.00 lakh spent against ₹157.00 lakh RE (100.0% utilization).
     * Tourist Assistance Force (TAF): ₹372.56 lakh spent against ₹380.00 lakh RE (98.04% utilization).
     * Tourism Publicity and Promotion: ₹6,627.96 lakh spent against ₹7,300.00 lakh RE (90.79% utilization).
   - Low-Utilization Schemes:
     * Publicity & Promotion (SC Sub-Plan): Only ₹34.50 lakh spent against ₹1,465.01 lakh RE (2.35% utilization).
     * Publicity & Promotion (Tribal Sub-Plan): Only ₹148.14 lakh spent against ₹1,100.00 lakh RE (13.47% utilization).
     * Tourist Place Development-17: ₹119.62 lakh spent against ₹717.59 lakh RE (16.67% utilization).

3. Analytical Limitations:
   - FY 2025-26 utilization is pro-rated up to December 2025 (9 months: ₹78.39 crore spent against ₹517.06 crore BE = 15.16% BE utilization). A significant proportion of government development project bills are audited and cleared in Q4 (January-March), so full-year absorption will be higher than the 9-month snapshot.
"""

with open("output/analysis/analysis_04_budget_utilization/analysis_04_findings.txt", "w", encoding="utf-8") as f:
    f.write(findings)

print("Analysis 04 finished successfully.")
