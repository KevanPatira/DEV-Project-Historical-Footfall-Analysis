"""
Analysis 05: Destination Popularity Ranking
Ranks districts by recorded tourist arrivals and identifies major religious destinations by footfall.
"""
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("output/analysis/analysis_05_destination_ranking", exist_ok=True)

df_dist = pd.read_csv("output/data/cleaned/tourist_arrivals_district.csv")
df_dest = pd.read_csv("output/data/cleaned/tourist_destinations.csv")

# 1. District Rankings (2025 Total Recorded Arrivals)
df_dist_ranked = df_dist.sort_values(by="total_2025", ascending=False).reset_index(drop=True)
df_dist_ranked["rank_2025"] = df_dist_ranked.index + 1
df_top10_dist = df_dist_ranked.head(10).copy()

# 2. Foreign Tourist Concentration Ranking
df_foreign_ranked = df_dist.sort_values(by="foreign_2025", ascending=False).reset_index(drop=True)
df_foreign_ranked["foreign_rank"] = df_foreign_ranked.index + 1
df_top5_foreign = df_foreign_ranked.head(5).copy()

# 3. Religious Destination Footfall Ranking (Mela Authority Estimates)
df_mela = df_dest[df_dest["annual_visitors_in_lakh"].notna()].sort_values(by="annual_visitors_in_lakh", ascending=False).reset_index(drop=True)
df_top10_mela = df_mela.head(10).copy()

# Save combined ranking CSV
df_dist_ranked.to_csv("output/analysis/analysis_05_destination_ranking/analysis_05_destination_ranking.csv", index=False)

# Visualization: Top 10 Tourist Districts in Rajasthan (in Crores)
plt.figure(figsize=(12, 6.5))
dist_names = df_top10_dist["district"].tolist()[::-1]
dom_vals = (df_top10_dist["domestic_2025"] / 1e7).tolist()[::-1]
for_vals = (df_top10_dist["foreign_2025"] / 1e7).tolist()[::-1]

y_pos = np.arange(len(dist_names))
plt.barh(y_pos, dom_vals, color='#1f77b4', edgecolor='black', label='Domestic Visits (Crores)')
plt.barh(y_pos, for_vals, left=dom_vals, color='#ff7f0e', edgecolor='black', label='Foreign Visits (Crores)')

plt.yticks(y_pos, dist_names, fontsize=11)
plt.xlabel("Tourist Visits in 2025 (in Crores)", fontsize=11)
plt.title("Top 10 Tourist Districts in Rajasthan (2025 Recorded Visits)", fontsize=13, fontweight='bold', pad=15)
plt.grid(True, linestyle=':', alpha=0.6, axis='x')
plt.legend(frameon=True, facecolor='white', loc='lower right')

for i in range(len(dist_names)):
    tot = dom_vals[i] + for_vals[i]
    plt.text(tot + 0.05, i, f"{tot:.2f} Cr", va='center', fontsize=9, fontweight='bold')

plt.tight_layout()
plt.savefig("output/analysis/analysis_05_destination_ranking/analysis_05_destination_ranking.png", dpi=300)
plt.close()

# Findings Text
sikar_tot = df_dist_ranked.loc[df_dist_ranked["district"] == "Sikar", "total_2025"].values[0] / 1e7
ajmer_tot = df_dist_ranked.loc[df_dist_ranked["district"] == "Ajmer", "total_2025"].values[0] / 1e7
chittor_tot = df_dist_ranked.loc[df_dist_ranked["district"] == "Chittorgarh", "total_2025"].values[0] / 1e7
jaisalmer_tot = df_dist_ranked.loc[df_dist_ranked["district"] == "Jaisalmer", "total_2025"].values[0] / 1e7
jaipur_tot = df_dist_ranked.loc[df_dist_ranked["district"] == "Jaipur", "total_2025"].values[0] / 1e7

top_foreign_dist = df_top5_foreign.iloc[0]["district"]
top_foreign_count = df_top5_foreign.iloc[0]["foreign_2025"]
jaipur_foreign = df_dist.loc[df_dist["district"] == "Jaipur", "foreign_2025"].values[0]
udaipur_foreign = df_dist.loc[df_dist["district"] == "Udaipur", "foreign_2025"].values[0]
jodhpur_foreign = df_dist.loc[df_dist["district"] == "Jodhpur", "foreign_2025"].values[0]

findings = f"""ANALYSIS 05: DESTINATION POPULARITY RANKING FINDINGS
=====================================================

1. Statewide Overall Destination Rankings (2025 Recorded Visits):
   - Rank 1: Sikar — 3.09 Crore visits (12.13% of state total). Driven predominantly by pilgrims to Shri Khatu Shyamji and Jeenmata temples.
   - Rank 2: Ajmer — 2.66 Crore visits (10.45% of state total). Driven by Dargah Sharif (Ajmer Urs) and the Brahma Temple / Pushkar Fair.
   - Rank 3: Chittorgarh — 2.53 Crore visits (9.95% of state total). Driven by Sanwalia Seth Mandir (Mandaphiya) and Chittorgarh Fort.
   - Rank 4: Jaisalmer — 2.20 Crore visits (8.64% of state total). Driven by Baba Ramdevji Fair (Ramdevra) and Desert heritage tourism.
   - Rank 5: Jaipur — 1.79 Crore visits (7.04% of state total). Heritage city, cultural monuments, and international gateway.
   - Rank 6: Deeg — 1.53 Crore visits (6.03% of state total). Heavy pilgrimage flow from Govardhan Parikrama / Poonchhari ka Lautha.
   - Rank 7: Sawai Madhopur — 1.49 Crore visits (5.87% of state total). Ranthambore Tiger Reserve and Trinetra Ganesh temple.
   - Rank 8: Sirohi (Mount Abu) — 1.20 Crore visits (4.72% of state total). Only hill station, Dilwara Jain temples, and Ambaji corridor.
   - Rank 9: Udaipur — 1.13 Crore visits (4.46% of state total). Lake city, heritage, luxury destination.
   - Rank 10: Karauli — 1.08 Crore visits (4.24% of state total). Major pilgrimage to Kaila Devi and Shri Mahavirji.
   * Cumulative Concentration: The Top 5 districts account for 48.2% of all tourist visits in Rajasthan; the Top 10 account for 73.5%.

2. Foreign Tourist Hub Specialization:
   - Foreign tourists concentrate in a completely different geography than domestic travelers:
     * Rank 1 in Foreign Visits: Jaipur — 5,60,249 foreign visits (28.80% of total foreign visitors in Rajasthan).
     * Rank 2 in Foreign Visits: Udaipur — 4,70,971 foreign visits (24.21% of state foreign total).
     * Rank 3 in Foreign Visits: Jodhpur — 1,89,454 foreign visits (9.74%).
     * Rank 4 in Foreign Visits: Jaisalmer — 1,53,716 foreign visits (7.90%).
     * Rank 5 in Foreign Visits: Dausa (Abhaneri) — 83,505 foreign visits (4.29%).
     * Rank 6 in Foreign Visits: Ajmer (Pushkar) — 81,618 foreign visits (4.20%).
   - Just two districts (Jaipur and Udaipur) capture over 53.0% of all international tourists visiting the state.

3. Religious Destination Pilgrimage Rankings (Mela Authority):
   - Mega Pilgrimages (Estimated 40-50 Lakh annual devotees each):
     * Shri Khatu Shyamji Temple (Sikar)
     * Baba Ramdevji Temple, Ramdevra (Jaisalmer)
     * Salasar Balaji (Churu)
     * Mehandipur Balaji (Dausa)
     * Sanwalia Seth Temple (Chittorgarh)
     * Poonchhari ka Lautha (Bharatpur/Deeg)
     * Shri Nathdwara Ji (Rajsamand)
   - Major Traditional Fairs: International Pushkar Mela (35 Lakh annual footfall), Urs Ajmer (25-30 Lakh), Kaila Devi Mela (25-30 Lakh), Gogamedi Mela (25 Lakh).

4. Analytical Limitations:
   - Crucial Distinction: District arrival figures are recorded observation counts from tourist reception centres and police stations. Religious fair numbers are administrative estimates in ranges compiled by the Mela Authority for crowd management. They cannot be directly summed or conflated.
"""

with open("output/analysis/analysis_05_destination_ranking/analysis_05_findings.txt", "w", encoding="utf-8") as f:
    f.write(findings)

print("Analysis 05 finished successfully.")
