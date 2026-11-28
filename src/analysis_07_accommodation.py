"""
Analysis 07: Accommodation and Tourism Infrastructure
Studies state-owned accommodation capacity, RTDC occupancy trends, and capital infrastructure investments.
"""
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("output/analysis/analysis_07_accommodation", exist_ok=True)

df_occ = pd.read_csv("output/data/cleaned/accommodation_data.csv")
df_units = pd.read_csv("output/data/cleaned/accommodation_units_inventory.csv")
df_dest = pd.read_csv("output/data/cleaned/tourist_destinations.csv")

# 1. Portfolio Breakdown
total_units = df_units["total_units"].sum()
operated_units = df_units["operated_by_corporation"].sum()
leased_units = df_units["on_lease_license"].sum()
closed_units = df_units["closed_units"].sum()

# Save analytical summary CSV
df_occ.to_csv("output/analysis/analysis_07_accommodation/analysis_07_accommodation_summary.csv", index=False)

# Visualization: RTDC Portfolio Operational Status & Room Occupancy Trend
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.5))

# Plot 1: Portfolio Status Donut
sizes = [operated_units, leased_units, closed_units]
labels = [f'Operated by RTDC\n({operated_units} units - 40%)', 
          f'Leased / Licensed\n({leased_units} units - 9.3%)', 
          f'Closed / Inoperative\n({closed_units} units - 50.7%)']
colors = ['#2ca02c', '#ff7f0e', '#d62728']
ax1.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=140,
        wedgeprops=dict(width=0.4, edgecolor='w'))
ax1.set_title("RTDC 75-Property Portfolio Operational Status", fontsize=12, fontweight='bold')

# Plot 2: Room & Bed Occupancy Trend (2020-21 to 2025-26)
years = df_occ["financial_year"].tolist()
room_occ = df_occ["room_occupancy_pct"].tolist()
bed_occ = df_occ["bed_occupancy_pct"].tolist()

ax2.plot(years, room_occ, marker='o', linewidth=2.5, color='#1f77b4', label='Room Occupancy (%)')
ax2.plot(years, bed_occ, marker='s', linewidth=2, linestyle='--', color='#e377c2', label='Bed Occupancy (%)')
ax2.set_title("RTDC Hotel Capacity Utilization (2020-21 to 2025-26)", fontsize=12, fontweight='bold')
ax2.set_xlabel("Financial Year", fontsize=11)
ax2.set_ylabel("Occupancy Rate (%)", fontsize=11)
ax2.set_ylim(0, 40)
ax2.grid(True, linestyle=':', alpha=0.6)
ax2.legend(frameon=True, facecolor='white', loc='lower right')

for i in range(len(years)):
    ax2.text(i, room_occ[i] + 1, f"{room_occ[i]:.1f}%", ha='center', fontsize=8, fontweight='bold', color='#1f77b4')

plt.tight_layout()
plt.savefig("output/analysis/analysis_07_accommodation/analysis_07_accommodation_trends.png", dpi=300)
plt.close()

# Findings Text
findings = f"""ANALYSIS 07: ACCOMMODATION AND INFRASTRUCTURE FINDINGS
======================================================

1. RTDC Property Asset Portfolio Status:
   - Total State-Owned Units: 75 properties.
   - Severe Asset Inactivity: More than half of the portfolio—38 out of 75 units (50.67%)—are closed and non-operational.
     * Hotels: Out of 39 hotels, 25 are operated by the corporation and 14 are closed.
     * Motels: Out of 18 roadside motels, only 2 are operational while 16 are closed.
     * Cafeterias: 4 out of 8 cafeterias are closed, 3 are on lease/license, and only 1 is operated.
     * Tourist Yatrikan & Janta Awas: All 3 Yatrikan units and 1 Janta Awas Griha are closed.
   - Operational Footprint: The corporation directly operates 30 properties, while 7 properties (including Palace on Wheels, Central Vista New Delhi, and Gandhi Vatika) are leased out or licensed.

2. Capacity and Occupancy Dynamics:
   - Available Physical Capacity: Currently operational RTDC properties provide 713 lettable rooms and 1,462 beds.
   - Low Average Occupancy:
     * Room occupancy hovered between 15.34% and 18.92% during the pandemic (2020-2022).
     * Occupancy rebounded post-pandemic to 26.20% (2022-23), 28.06% (2023-24), 29.77% (2024-25), and 28.50% in 2025-26 (up to Dec 2025).
     * Despite tourist arrivals in Rajasthan surging past 25 crore visits, RTDC hotels captured only 1.34 lakh guests in 2024-25 and 1.97 lakh guests in 2025-26 (Dec 2025). This demonstrates that private sector hotels, guest houses, homestays, and dharamshalas absorb over 99.9% of tourist accommodations.

3. Strategic Capital Infrastructure Investments:
   - Iconic Destination Scheme (SASCI - 100% Central Assistance):
     * Amer-Nahargarh Complex: ₹49.31 crore sanctioned (₹32.54 crore released).
     * Jal Mahal Tourism Development: ₹96.61 crore sanctioned (₹63.76 crore released).
     * Total SASCI allocation = ₹145.92 crore (66% first tranche released).
   - Swadesh Darshan 2.0 Pilgrimage Upgrades:
     * Shri Khatu Shyamji Temple, Sikar: ₹87.87 crore.
     * Shri Karni Mata Temple, Bikaner: ₹22.57 crore.
     * Malaseri Dungari, Bhilwara: ₹48.73 crore.
     * Keshoraipatan Spiritual Experience, Bundi: ₹21.65 crore.
     * Total Swadesh Darshan allocation = ₹180.82 crore.

4. Analytical Limitations:
   - Private sector accommodation data (commercial hotel bed counts, unorganized homestays, and dharamshala capacity) is not published in the department's progress report. Capacity metrics reflect only state-owned RTDC properties.
"""

with open("output/analysis/analysis_07_accommodation/analysis_07_findings.txt", "w", encoding="utf-8") as f:
    f.write(findings)

print("Analysis 07 finished successfully.")
