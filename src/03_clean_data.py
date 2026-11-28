"""
Step 3: Clean and standardize raw data into output/data/cleaned/
Produces:
1. tourist_arrivals.csv
2. tourism_budget_expenditure.csv
3. tourist_destinations.csv
4. accommodation_data.csv
5. tourism_events.csv
6. tourist_assistance_services.csv
7. page_inventory.csv
8. data_quality_log.csv
"""
import os
import pandas as pd
import numpy as np

os.makedirs("output/data/cleaned", exist_ok=True)

# 1. Page Inventory
df_pi = pd.read_csv("output/data/raw/page_inventory.csv")
df_pi.columns = [col.lower().replace(" ", "_") for col in df_pi.columns]
df_pi.to_csv("output/data/cleaned/page_inventory.csv", index=False, encoding="utf-8-sig")

# 2. Tourist Arrivals (Clean consolidated historical + monthly + district-level indicators)
df_hist = pd.read_csv("output/data/raw/tourist_arrivals_historical_raw.csv")
df_hist.columns = [col.lower().replace(" ", "_") for col in df_hist.columns]
# Standard cleaning
df_hist["domestic_share_pct"] = (df_hist["domestic_tourists"] / df_hist["total_tourists"] * 100).round(2)
df_hist["foreign_share_pct"] = (df_hist["foreign_tourists"] / df_hist["total_tourists"] * 100).round(2)
df_hist.to_csv("output/data/cleaned/tourist_arrivals.csv", index=False)

# Also save cleaned variants for specific granular analyses
df_monthly = pd.read_csv("output/data/raw/tourist_arrivals_monthly_raw.csv")
df_monthly.to_csv("output/data/cleaned/tourist_arrivals_monthly.csv", index=False)

df_dist = pd.read_csv("output/data/raw/tourist_arrivals_district_raw.csv")
df_dist["growth_total_pct"] = ((df_dist["total_2025"] - df_dist["total_2024"]) / df_dist["total_2024"] * 100).round(2)
df_dist["growth_domestic_pct"] = ((df_dist["domestic_2025"] - df_dist["domestic_2024"]) / df_dist["domestic_2024"] * 100).round(2)
df_dist["growth_foreign_pct"] = np.where(
    df_dist["foreign_2024"] > 0,
    ((df_dist["foreign_2025"] - df_dist["foreign_2024"]) / df_dist["foreign_2024"] * 100).round(2),
    np.nan
)
df_dist["state_share_2025_pct"] = (df_dist["total_2025"] / df_dist["total_2025"].sum() * 100).round(2)
df_dist.to_csv("output/data/cleaned/tourist_arrivals_district.csv", index=False)

# 3. Tourism Budget and Expenditure
df_budget = pd.read_csv("output/data/raw/tourism_budget_expenditure_raw.csv")
# Calculate utilization against revised estimate where available, else budget estimate
df_budget["utilization_re_pct"] = np.where(
    df_budget["revised_estimate_lakh"].notna() & (df_budget["revised_estimate_lakh"] > 0),
    (df_budget["actual_expenditure_lakh"] / df_budget["revised_estimate_lakh"] * 100).round(2),
    np.nan
)
df_budget["utilization_be_pct"] = np.where(
    df_budget["budget_estimate_lakh"].notna() & (df_budget["budget_estimate_lakh"] > 0),
    (df_budget["actual_expenditure_lakh"] / df_budget["budget_estimate_lakh"] * 100).round(2),
    np.nan
)
df_budget.to_csv("output/data/cleaned/tourism_budget_expenditure.csv", index=False)

# Schemes cleaned
df_schemes = pd.read_csv("output/data/raw/tourism_schemes_budget_raw.csv")
df_schemes["utilization_2024_25_re_pct"] = np.where(
    df_schemes["re_2024_25_lakh"] > 0.05,
    (df_schemes["exp_2024_25_lakh"] / df_schemes["re_2024_25_lakh"] * 100).round(2),
    np.nan
)
df_schemes["utilization_2025_26_be_pct"] = np.where(
    df_schemes["be_2025_26_lakh"] > 0.05,
    (df_schemes["exp_2025_26_lakh"] / df_schemes["be_2025_26_lakh"] * 100).round(2),
    np.nan
)
df_schemes.to_csv("output/data/cleaned/tourism_schemes_budget.csv", index=False)

# 4. Tourist Destinations
df_dest = pd.read_csv("output/data/raw/tourist_destinations_raw.csv")
# Normalize visitor figures
df_dest["annual_visitors_in_lakh"] = (df_dest["annual_visitors_midpoint"] / 100000.0).round(2)
df_dest.to_csv("output/data/cleaned/tourist_destinations.csv", index=False)

# 5. Accommodation Data
df_rtdc_occ = pd.read_csv("output/data/raw/rtdc_occupancy_capacity_raw.csv")
df_rtdc_occ.to_csv("output/data/cleaned/accommodation_data.csv", index=False)

df_rtdc_units = pd.read_csv("output/data/raw/rtdc_units_inventory_raw.csv")
df_rtdc_units["operational_share_pct"] = (df_rtdc_units["operated_by_corporation"] / df_rtdc_units["total_units"] * 100).round(2)
df_rtdc_units["closed_share_pct"] = (df_rtdc_units["closed_units"] / df_rtdc_units["total_units"] * 100).round(2)
df_rtdc_units.to_csv("output/data/cleaned/accommodation_units_inventory.csv", index=False)

df_rtdc_fin = pd.read_csv("output/data/raw/rtdc_financials_raw.csv")
df_rtdc_fin.to_csv("output/data/cleaned/accommodation_financials.csv", index=False)

# 6. Tourism Events
df_events = pd.read_csv("output/data/raw/tourism_events_raw.csv")
df_events["start_date"] = pd.to_datetime(df_events["start_date"])
df_events["end_date"] = pd.to_datetime(df_events["end_date"])
df_events["duration_days"] = (df_events["end_date"] - df_events["start_date"]).dt.days + 1
df_events.to_csv("output/data/cleaned/tourism_events.csv", index=False)

# 7. Tourist Assistance Services
df_taf = pd.read_csv("output/data/raw/tourist_assistance_services_raw.csv")
df_taf["security_guards_share_pct"] = (df_taf["security_guards"] / df_taf["total_strength"] * 100).round(2)
df_taf["statewide_share_pct"] = (df_taf["total_strength"] / df_taf["total_strength"].sum() * 100).round(2)
df_taf.to_csv("output/data/cleaned/tourist_assistance_services.csv", index=False)

df_tout = pd.read_csv("output/data/raw/taf_enforcement_cases_raw.csv")
df_tout.to_csv("output/data/cleaned/taf_enforcement_cases.csv", index=False)

# 8. Data Quality Log
df_dq = pd.read_csv("output/data/raw/data_quality_log.csv")
df_dq.to_csv("output/data/cleaned/data_quality_log.csv", index=False)

print("\n--- Step 3 Complete: Cleaned datasets exported successfully ---")
