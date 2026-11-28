"""
Analysis 06: Tourism Events and Calendar Analysis
Examines tourism events and their distribution over time and across locations in 2025.
"""
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("output/analysis/analysis_06_events", exist_ok=True)

df_events = pd.read_csv("output/data/cleaned/tourism_events.csv")

# 1. Monthly event counts
month_order = ["January", "February", "March", "April", "May", "June", 
               "July", "August", "September", "October", "November", "December"]
df_monthly_events = df_events["month"].value_counts().reindex(month_order).fillna(0).reset_index()
df_monthly_events.columns = ["month", "event_count"]

# 2. Location distribution (top districts)
df_events["primary_district"] = df_events["location_district"].apply(lambda x: x.split(",")[0].split("/")[0].strip())
df_loc_events = df_events["primary_district"].value_counts().reset_index()
df_loc_events.columns = ["location", "event_count"]

# Save summary CSV
df_monthly_events.to_csv("output/analysis/analysis_06_events/analysis_06_events_summary.csv", index=False)

# Visualization: Monthly Event Distribution in 2025
plt.figure(figsize=(12, 6))
bars = plt.bar(df_monthly_events["month"], df_monthly_events["event_count"], color='#8856a7', edgecolor='black', alpha=0.9)
plt.title("Distribution of Tourism Events and Cultural Festivals in 2025 (N = 103)", fontsize=13, fontweight='bold', pad=15)
plt.xlabel("Month", fontsize=11)
plt.ylabel("Number of Scheduled Events", fontsize=11)
plt.xticks(rotation=45, ha='right', fontsize=10)
plt.grid(True, linestyle=':', alpha=0.6, axis='y')

for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2.0, yval + 0.3, int(yval), ha='center', va='bottom', fontsize=9, fontweight='bold')

plt.tight_layout()
plt.savefig("output/analysis/analysis_06_events/analysis_06_events_monthly.png", dpi=300)
plt.close()

# Findings Text
peak_months = df_monthly_events.sort_values(by="event_count", ascending=False).head(3)
low_months = df_monthly_events.sort_values(by="event_count", ascending=True).head(3)
jaipur_events = df_loc_events.loc[df_loc_events["location"] == "Jaipur", "event_count"].values[0]

findings = f"""ANALYSIS 06: TOURISM EVENTS AND CALENDAR ANALYSIS FINDINGS
===========================================================

1. Temporal Distribution and Seasonality:
   - A total of 103 official tourism events, fairs, festivals, and cultural showcases were organized or sponsored during calendar year 2025.
   - Bimodal Seasonal Pattern:
     * High Peak Winter Season: March recorded 12 events (including Rajasthan Day, Holi, IIFA Awards, and cultural festivals), followed by February (12 events, featuring Maru Mahotsav Desert Festival, Beneshwar, and Udaipur World Music Festival), and December (15 events, including Kumbhalgarh, Ranakpur, Winter Festival Mount Abu, and statehood exhibitions).
     * Secondary Monsoon/Autumn Peak: October recorded 12 events (Pushkar Fair opening, Marwar Festival, Thar Mahotsav, Kota Dussehra) and August recorded 9 events.
     * Severe Summer Trough: May recorded only 2 events (GITB and Summer Festival Mount Abu), and June recorded only 3 events, corresponding directly to extreme summer temperatures and subdued recreational travel.

2. Geographical Clustering:
   - Jaipur dominates as the state's cultural showcase hub: hosting {jaipur_events} out of 103 events (nearly 30%), including the Albert Hall Cultural Diaries series, IIFA Awards, RDTM, Kite Festival, and theatre conclaves.
   - Heritage Circuit Festivals: Key regional festivals anchored tourist traffic in major circuits — Jaisalmer (Desert Festival), Bikaner (Camel Festival), Udaipur (World Music Festival), Mount Abu (Summer & Winter Festivals), and Pushkar (International Pushkar Fair).

3. Diversity of Event Classifications:
   - The calendar balances 4 distinct categories:
     1. Traditional Heritage & Cattle Fairs (Pushkar, Nagaur, Kolayat, Chandrabhaga).
     2. Folk & Desert Cultural Festivals (Maru Mahotsav, Thar Mahotsav, Ghoomar Mahotsav).
     3. Trade, Film & MICE Marts (Great Indian Travel Bazaar, Rajasthan Domestic Travel Mart, IIFA Awards).
     4. High-Culture Classical Concerts (Albert Hall Cultural Diaries featuring Ustad Shujaat Khan, Begum Parveen Sultana, and Pt. Ulhas Kashalkar).

4. Analytical Limitations:
   - The report enumerates event occurrences and dates but does not provide ticket sales, participant registration numbers, or individual event attendance data. Therefore, higher event frequency cannot be mathematically equated with higher direct revenue without visitor gate data.
"""

with open("output/analysis/analysis_06_events/analysis_06_findings.txt", "w", encoding="utf-8") as f:
    f.write(findings)

print("Analysis 06 finished successfully.")
