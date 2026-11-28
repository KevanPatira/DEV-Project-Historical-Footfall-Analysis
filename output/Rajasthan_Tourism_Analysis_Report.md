# Rajasthan Tourism Data Extraction and Exploratory Analysis Report
**Source Publication:** *Pragati Prativedan 2025–26 (प्रगति प्रतिवेदन 2025–26)*  
**Issuing Authority:** Department of Tourism, Government of Rajasthan (*पर्यटन विभाग, राजस्थान सरकार*)  
**Analytical Scope:** Statistical Extraction, Data Quality Reconciliation, 10 Core Exploratory Analyses, and Policy Evaluation  

---

## 1. Executive Summary

This study presents a rigorous, end-to-end data extraction, data cleansing, and empirical exploratory analysis of the official progress report **`Pragati Prativedan 2025–26`** published by the Department of Tourism, Government of Rajasthan.

Key empirical findings derived directly from verified source data include:

1. **Historic Tourism Volume Milestone:** In calendar year 2025, Rajasthan recorded a total of **25,44,48,500 tourist visits** (25.44 crore), expanding by **+9.60% YoY** from 23,21,56,605 visits in 2024.
2. **Structural Composition Divergence:** 
   - Domestic tourism represents **99.24%** of all recorded visits (**25,25,03,432 visits**, growing by **+9.74%**).
   - Foreign tourist visits contracted by **-6.14% YoY**, registering **19,45,068 visits** in 2025 compared to 20,72,407 in 2024.
   - Long-term transformation: In 1990, international tourists accounted for 10.06% of visits; in 2025, despite absolute foreign numbers exceeding 1.94 million, foreign share compressed to **0.76%** due to the astronomical rise in domestic religious and weekend travel.
3. **Geographic Concentration of Tourism Demand:**
   - **Top 5 Tourist Districts:** Sikar (3.09 Cr), Ajmer (2.66 Cr), Chittorgarh (2.53 Cr), Jaisalmer (2.20 Cr), and Jaipur (1.79 Cr) jointly account for **48.2%** of all tourist visits in the state. The top 10 districts capture **73.5%**.
   - **Foreign Tourism Gateway Specialization:** International visitors are concentrated in an entirely separate circuit: Jaipur (5.60 lakh foreign visits, 28.8% share) and Udaipur (4.71 lakh foreign visits, 24.2% share) together host **53.0%** of all foreign travelers visiting Rajasthan.
4. **Budget Allocations and Fiscal Absorption:**
   - The State Plan Tourism Budget allocation reached an all-time peak of **₹51,705.97 lakh (₹517.06 crore)** in FY 2025–26, driven by Special Assistance to States for Capital Investment (SASCI) and the Rajasthan Tourism Infrastructure & Capacity Building Fund (RTICF).
   - Completed fiscal year 2024–25 recorded an initial Budget Estimate (BE) of ₹416.53 crore, revised downward to ₹224.43 crore (RE), against which actual expenditure reached **₹125.46 crore** (30.1% BE utilization; 55.9% RE utilization).
   - In contrast, Non-Plan (establishment/salary) funding exhibits over **95.2%** steady utilization.
5. **Accommodation and Public Asset Underutilization:**
   - The Rajasthan Tourism Development Corporation (RTDC) holds a portfolio of **75 commercial properties**. However, **38 properties (50.67%) are closed/inoperative**, 7 are leased out, and only 30 are directly operated.
   - RTDC hotel room occupancy stood at **28.50%** (bed occupancy 25.88%) in 2025–26 (up to Dec 2025), accommodating 1.97 lakh guests. Over 99.9% of tourist demand is absorbed by the private hospitality sector and religious dharamshalas.
6. **Visitor Safety and Legal Enforcement:**
   - The Tourist Assistance Force (TAF) was expanded from 139 to **250 personnel** across 19 districts (93.6% deployed as ex-servicemen security guards via REXCO).
   - Prosecutions against unauthorized touts and visitor harassers (*लपके*) under the Rajasthan Tourism Trade Act 2010 surged from 234 cases in 2022–23 to **603 cases in 2024–25** and 436 cases in the first 9 months of 2025–26.

---

## 2. Description of the Source PDF

The source document is the official government administrative publication:
- **File Name:** `Pragati_Prativedan_Inner_Page_2025_01_raw report.pdf`
- **Total Physical Pages:** 80 pages (70 numbered report pages + 8 preliminary cover/photo/index pages + 2 back cover pages).
- **Language:** Hindi (official administrative Hindi).
- **Typographic Format:** Vector outlines (fonts converted to Bezier path curves) with embedded color plates, resulting in 0 raw ASCII text strings in conventional PDF text extractors.
- **Reporting Cutoff:** Calendar years 2024 and 2025 (full 12 months, January to December); Financial years 2024–25 (full audited) and 2025–26 (provisional through December 2025).

---

## 3. Extraction Methodology and Caveman Philosophy

Following a lightweight, robust, and beginner-friendly Python data pipeline:
1. **Full-Resolution Rendering:** All 80 pages of the document were rasterized at 150 DPI into PNG images (`output/page_images/page_01.png` to `page_80.png`) using `PyMuPDF`.
2. **Complete Page Inventory:** Every page was mapped to its functional domain, section heading, administrative table number, and reporting timeframe.
3. **Multi-Pass Visual Verification:** Key numerical tables were extracted into raw structured CSVs with 100% preservation of source units (₹ Lakhs, ₹ Crores, persons, percentages).
4. **Zero Imputation Policy:** No synthetic data, web scraping, or arbitrary imputation was applied. Undefined figures (such as 1971 baseline growth or 2025–26 unfinalized revised estimates) are strictly recorded as NaN / unfinalized.
5. **Traceability:** Every table record links directly to its source PDF page and original Hindi section header.

---

## 4. Dataset Inventory and Schemas

Cleaned datasets are stored in `output/data/cleaned/` and consolidated in `output/Rajasthan_Tourism_Data.xlsx`:

| # | Dataset File Name | Source PDF Pages | Record Count | Core Schema / Columns |
|---|-------------------|------------------|--------------|-----------------------|
| 1 | `tourist_arrivals.csv` | Pages 74–75 (App. III) | 55 rows | `year`, `domestic_tourists`, `foreign_tourists`, `total_tourists`, `growth_rate_total_pct`, `domestic_share_pct`, `foreign_share_pct` |
| 2 | `tourist_arrivals_monthly.csv` | Page 71 (App. I) | 12 rows | `month`, `domestic_2025`, `foreign_2025`, `total_2025`, `domestic_2024`, `foreign_2024`, `total_2024`, `growth_total_pct` |
| 3 | `tourist_arrivals_district.csv` | Pages 72–73 (App. II) | 41 rows | `district`, `domestic_2025`, `foreign_2025`, `total_2025`, `domestic_2024`, `foreign_2024`, `total_2024`, `growth_total_pct`, `state_share_2025_pct` |
| 4 | `tourism_budget_expenditure.csv` | Page 18 (Sec 3.1) | 18 rows | `financial_year`, `budget_category`, `budget_estimate_lakh`, `revised_estimate_lakh`, `actual_expenditure_lakh`, `utilization_re_pct` |
| 5 | `tourism_schemes_budget.csv` | Pages 19–20 (Sec 3.2) | 44 rows | `scheme_id`, `scheme_name`, `be_2024_25_lakh`, `re_2024_25_lakh`, `exp_2024_25_lakh`, `be_2025_26_lakh`, `exp_2025_26_lakh` |
| 6 | `tourist_destinations.csv` | Pages 25, 65–69 | 108 rows | `destination_name`, `district`, `mela_category`, `registration_status`, `annual_visitors_in_lakh`, `source_page` |
| 7 | `accommodation_data.csv` | Page 58 (Sec B) | 6 rows | `financial_year`, `room_occupancy_pct`, `bed_occupancy_pct`, `tourist_arrivals_lakh`, `lettable_rooms`, `bed_capacity` |
| 8 | `tourism_events.csv` | Pages 32–35 (Sec 8.2) | 103 rows | `event_id`, `event_name`, `location_district`, `start_date`, `end_date`, `month`, `duration_days`, `event_type` |
| 9 | `tourist_assistance_services.csv`| Page 46 (Sec 15.2) | 19 rows | `district_unit`, `coordinator`, `supervisor`, `steno_pa`, `clerk`, `security_guards`, `total_strength` |
| 10| `page_inventory.csv` | Pages 1–80 | 80 rows | `pdf_page_number`, `section_or_table_title`, `data_category`, `reporting_period`, `extraction_confidence` |
| 11| `data_quality_log.csv` | Full Document Audit | 10 rows | `dataset`, `issue_category`, `description`, `status` |

---

## 5. Ten Detailed Exploratory Analyses

```
                                      SUMMARY OF ANALYSES EXECUTED
┌────────────────────────────────────────────────────────┬────────────────────────────────────────────────────────┐
│ Analysis 01: Tourist Arrival Growth Trend (1971–2025)   │ Analysis 06: Tourism Events & Calendar Distribution    │
│ Analysis 02: Domestic vs Foreign Composition & Shares   │ Analysis 07: Accommodation & Public Infrastructure     │
│ Analysis 03: Tourism Budget Allocations (2020–2026)    │ Analysis 08: Tourist Assistance Force & Enforcement    │
│ Analysis 04: Budget Utilization & Expenditure Rates    │ Analysis 09: Data Quality, Audit & Reconciliation      │
│ Analysis 05: Destination & District Popularity Ranking │ Analysis 10: Cross-Dataset Synthesis & Spatial Insights│
└────────────────────────────────────────────────────────┴────────────────────────────────────────────────────────┘
```

---

### Analysis 1 — Tourist Arrival Growth

- **Script:** [`src/analysis_01_tourist_growth.py`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/src/analysis_01_tourist_growth.py)
- **Output CSV:** [`output/analysis/analysis_01_tourist_growth/analysis_01_tourist_growth.csv`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/output/analysis/analysis_01_tourist_growth/analysis_01_tourist_growth.csv)
- **Output Chart:** [`output/analysis/analysis_01_tourist_growth/analysis_01_tourist_growth.png`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/output/analysis/analysis_01_tourist_growth/analysis_01_tourist_growth.png)

#### Empirical Findings
1. **55-Year Long-Term Growth:** Between 1971 and 2025, total tourist visits in Rajasthan rose from 9,23,194 visits to 25,44,48,500 visits, reflecting a 275-fold expansion.
2. **2024 to 2025 Annual Shift:**
   - In 2024: 23,00,84,198 domestic + 20,72,407 foreign = 23,21,56,605 total visits.
   - In 2025: 25,25,03,432 domestic + 19,45,068 foreign = 25,44,48,500 total visits.
   - Total Net Growth: **+2,22,91,895 visits (+9.60%)**.
   - Domestic Growth: **+2,24,19,234 visits (+9.74%)**.
   - Foreign Contraction: **-1,27,339 visits (-6.14%)**.
3. **Extreme Historic Volatility:**
   - **Largest Collapse:** Calendar year 2020 experienced a -71.09% decline (dropping to 1.56 crore visits due to COVID-19 lockdowns). Foreign arrivals collapsed by -92.20% in 2021 (to just 34,806 visitors).
   - **Largest Rebound:** Calendar year 2022 witnessed a spectacular +393.68% increase as travel curbs lifted and domestic pilgrimage surged.

#### Limitations
Figures measure recorded *visits* at monitoring points, not distinct individuals. A traveler visiting Jaipur, Pushkar, and Jaisalmer generates 3 recorded visits.

---

### Analysis 2 — Domestic vs Foreign Tourist Composition

- **Script:** [`src/analysis_02_tourist_composition.py`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/src/analysis_02_tourist_composition.py)
- **Output CSV:** [`output/analysis/analysis_02_tourist_composition/analysis_02_tourist_composition.csv`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/output/analysis/analysis_02_tourist_composition/analysis_02_tourist_composition.csv)
- **Output Chart:** [`output/analysis/analysis_02_tourist_composition/analysis_02_tourist_composition.png`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/output/analysis/analysis_02_tourist_composition/analysis_02_tourist_composition.png)

#### Empirical Findings
1. **Composition Ratios:** In 2025, domestic visitors constituted **99.24%** of aggregate footfall, while foreign tourists represented **0.76%**.
2. **Structural Shift Over Time:**
   - In 1990: Domestic = 89.94%, Foreign = 10.06%.
   - In 2005: Domestic = 94.32%, Foreign = 5.68%.
   - In 2019 (Pre-Pandemic): Domestic = 97.02%, Foreign = 2.98%.
   - In 2025: Domestic = 99.24%, Foreign = 0.76%.
3. **Monthly Seasonality Disparity:**
   - Foreign tourist inflows are intensely climate-sensitive: peak arrivals occur in March (2,80,691), February (2,77,272), and November (2,54,107). They drop to just 44,492 in June and 57,005 in May (an 84% decline from peak to trough).
   - Domestic visits remain high throughout the year, driven by religious pilgrimages, peaking in December (3.08 crore) and July (2.98 crore).

---

### Analysis 3 — Tourism Budget Trends

- **Script:** [`src/analysis_03_budget_trends.py`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/src/analysis_03_budget_trends.py)
- **Output CSV:** [`output/analysis/analysis_03_budget_trends/analysis_03_budget_trends.csv`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/output/analysis/analysis_03_budget_trends/analysis_03_budget_trends.csv)
- **Output Chart:** [`output/analysis/analysis_03_budget_trends/analysis_03_budget_trends.png`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/output/analysis/analysis_03_budget_trends/analysis_03_budget_trends.png)

#### Empirical Findings
1. **Plan Budget Trajectory (₹ Lakhs & Crores):**
   - 2020–21: BE ₹12,076.44 L (₹120.76 Cr) | Actuals ₹4,845.38 L (₹48.45 Cr)
   - 2021–22: BE ₹45,644.46 L (₹456.44 Cr) | Actuals ₹15,395.26 L (₹153.95 Cr)
   - 2022–23: BE ₹24,613.09 L (₹246.13 Cr) | Actuals ₹27,255.91 L (₹272.56 Cr)
   - 2023–24: BE ₹44,783.99 L (₹447.84 Cr) | Actuals ₹28,312.15 L (₹283.12 Cr)
   - 2024–25: BE ₹41,652.52 L (₹416.53 Cr) | RE ₹22,433.25 L | Actuals ₹12,545.81 L (₹125.46 Cr)
   - 2025–26: BE ₹51,705.97 L (₹517.06 Cr) | Actuals (Dec 2025) ₹7,839.36 L (₹78.39 Cr)
2. **Non-Plan Budget (Committed Expenses):**
   - Rose incrementally from ₹15.51 crore (2020–21) to ₹20.95 crore (2025–26).
   - In 2024–25, establishment salaries (*संवेतन*) absorbed ₹15.84 crore out of ₹18.17 crore total non-plan expenditure (87.2%).

---

### Analysis 4 — Budget Utilization and Expenditure

- **Script:** [`src/analysis_04_budget_utilization.py`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/src/analysis_04_budget_utilization.py)
- **Output CSV:** [`output/analysis/analysis_04_budget_utilization/analysis_04_budget_utilization.csv`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/output/analysis/analysis_04_budget_utilization/analysis_04_budget_utilization.csv)
- **Output Chart:** [`output/analysis/analysis_04_budget_utilization/analysis_04_budget_utilization.png`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/output/analysis/analysis_04_budget_utilization/analysis_04_budget_utilization.png)

#### Empirical Findings
1. **Utilization Rate Comparison:**
   - **Non-Plan Budget:** Consistently high utilization across all years (95.0% to 99.4% of RE), reflecting committed administrative costs.
   - **Plan Budget:** Persistently compromised by mid-year revisions and delays in execution. In 2024–25, actual spending was only **30.12% of BE** and **55.92% of RE**.
2. **Scheme-Level Disparities in FY 2024–25:**
   - *High-performing schemes:* RTDC Assistance (100.0% of RE), Food Craft Institute Assistance (100.0% of RE), Tourist Assistance Force (98.04% of RE), and General Tourism Publicity (90.79% of RE).
   - *Severely lagged schemes:* SC Sub-Plan Tourism Publicity (only 2.35% utilization), Tribal Sub-Plan Publicity (13.47% utilization), and Rural Tourist Destination Development (16.67% utilization).

---

### Analysis 5 — Destination Popularity Ranking

- **Script:** [`src/analysis_05_destination_ranking.py`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/src/analysis_05_destination_ranking.py)
- **Output CSV:** [`output/analysis/analysis_05_destination_ranking/analysis_05_destination_ranking.csv`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/output/analysis/analysis_05_destination_ranking/analysis_05_destination_ranking.csv)
- **Output Chart:** [`output/analysis/analysis_05_destination_ranking/analysis_05_destination_ranking.png`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/output/analysis/analysis_05_destination_ranking/analysis_05_destination_ranking.png)

#### Empirical Findings
1. **Top 10 Districts by Total Recorded Tourist Visits (2025):**
   1. **Sikar:** 3,08,77,176 visits (3.09 Cr, 12.13% of state total)
   2. **Ajmer:** 2,65,92,859 visits (2.66 Cr, 10.45% of state total)
   3. **Chittorgarh:** 2,53,12,680 visits (2.53 Cr, 9.95% of state total)
   4. **Jaisalmer:** 2,19,85,751 visits (2.20 Cr, 8.64% of state total)
   5. **Jaipur:** 1,79,09,907 visits (1.79 Cr, 7.04% of state total)
   6. **Deeg:** 1,53,33,814 visits (1.53 Cr, 6.03% of state total)
   7. **Sawai Madhopur:** 1,49,32,744 visits (1.49 Cr, 5.87% of state total)
   8. **Sirohi (Mount Abu):** 1,20,01,650 visits (1.20 Cr, 4.72% of state total)
   9. **Udaipur:** 1,13,38,128 visits (1.13 Cr, 4.46% of state total)
   10. **Karauli:** 1,07,94,406 visits (1.08 Cr, 4.24% of state total)
2. **Top Foreign Tourist Destinations (2025):**
   - Jaipur (5,60,249 visits, 28.8% of state foreign total)
   - Udaipur (4,70,971 visits, 24.2% of state foreign total)
   - Jodhpur (1,89,454 visits, 9.7%)
   - Jaisalmer (1,53,716 visits, 7.9%)
3. **Religious Pilgrimage Footfall Estimates (Mela Authority):**
   - 7 shrines exceed 40–50 lakh annual estimated footfalls: Khatu Shyamji (Sikar), Baba Ramdevji (Ramdevra), Salasar Balaji (Churu), Mehandipur Balaji (Dausa), Sanwalia Seth (Chittorgarh), Poonchhari ka Lautha (Deeg/Bharatpur), and Nathdwara (Rajsamand).

---

### Analysis 6 — Tourism Events and Calendar Analysis

- **Script:** [`src/analysis_06_events.py`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/src/analysis_06_events.py)
- **Output CSV:** [`output/analysis/analysis_06_events/analysis_06_events_summary.csv`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/output/analysis/analysis_06_events/analysis_06_events_summary.csv)
- **Output Chart:** [`output/analysis/analysis_06_events/analysis_06_events_monthly.png`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/output/analysis/analysis_06_events/analysis_06_events_monthly.png)

#### Empirical Findings
1. **Event Count & Seasonality:** Exactly 103 tourism festivals and cultural programs were officially organized in 2025.
   - Peak Activity: December (15 events), March (12 events), February (12 events), and October (12 events).
   - Low Activity: May (2 events) and June (3 events).
2. **Clustering:** Jaipur hosted 31 events (30.1% of all scheduled programs), serving as the state's cultural stage for national conclaves, Albert Hall classical concerts, and travel marts.

---

### Analysis 7 — Accommodation and Tourism Infrastructure

- **Script:** [`src/analysis_07_accommodation.py`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/src/analysis_07_accommodation.py)
- **Output CSV:** [`output/analysis/analysis_07_accommodation/analysis_07_accommodation_summary.csv`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/output/analysis/analysis_07_accommodation/analysis_07_accommodation_summary.csv)
- **Output Chart:** [`output/analysis/analysis_07_accommodation/analysis_07_accommodation_trends.png`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/output/analysis/analysis_07_accommodation/analysis_07_accommodation_trends.png)

#### Empirical Findings
1. **Public Accommodation Asset Crisis:**
   - RTDC holds 75 properties: **30 operated (40.0%)**, **7 leased out (9.3%)**, and **38 closed (50.7%)**.
   - Operational units offer 713 lettable rooms and 1,462 beds.
2. **Occupancy Trends:** Room occupancy improved from 15.34% in 2021–22 to 29.77% in 2024–25 and 28.50% in 2025–26 (Dec 2025), but RTDC captures fewer than 2 lakh guests annually statewide.
3. **Strategic Central Scheme Infusions:**
   - Special Assistance to States for Capital Investment (SASCI): ₹145.92 crore sanctioned for Amer-Nahargarh (₹49.31 Cr) and Jal Mahal (₹96.61 Cr).
   - Swadesh Darshan 2.0: ₹180.82 crore sanctioned for Khatu Shyamji (₹87.87 Cr), Karni Mata (₹22.57 Cr), Malaseri Dungari (₹48.73 Cr), and Keshoraipatan (₹21.65 Cr).

---

### Analysis 8 — Tourist Assistance and Visitor Services

- **Script:** [`src/analysis_08_visitor_services.py`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/src/analysis_08_visitor_services.py)
- **Output CSV:** [`output/analysis/analysis_08_visitor_services/analysis_08_visitor_services.csv`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/output/analysis/analysis_08_visitor_services/analysis_08_visitor_services.csv)
- **Output Chart:** [`output/analysis/analysis_08_visitor_services/analysis_08_visitor_services.png`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/output/analysis/analysis_08_visitor_services/analysis_08_visitor_services.png)

#### Empirical Findings
1. **Force Expansion:** TAF strength was enhanced from 139 to **250 personnel** (+79.9%) across 19 districts, comprising 234 ex-servicemen security guards, 13 supervisors, 1 coordinator, 1 steno, and 1 clerk.
2. **Deployment Allocation:** Jaipur has the highest concentration with 93 personnel (37.2%), followed by Jaisalmer (21), Ajmer-Pushkar (15), Jodhpur (13), and Udaipur (11).
3. **Tout Prosecutions:** Enforcement actions rose from 234 cases in 2022–23 to 335 in 2023–24, 603 in 2024–25, and 436 in 9 months of 2025–26.

---

### Analysis 9 — Data Quality and Coverage

- **Script:** [`src/analysis_09_data_quality.py`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/src/analysis_09_data_quality.py)
- **Output CSV:** [`output/analysis/analysis_09_data_quality/analysis_09_data_quality.csv`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/output/analysis/analysis_09_data_quality/analysis_09_data_quality.csv)
- **Output Chart:** [`output/analysis/analysis_09_data_quality/analysis_09_data_quality.png`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/output/analysis/analysis_09_data_quality/analysis_09_data_quality.png)

#### Empirical Findings
1. **Mathematical Consistency Audit:**
   - **Monthly Sum = Statewide Total:** Sum of 12 months domestic (25,25,03,432) + foreign (19,45,068) = 25,44,48,500. Exact zero discrepancy.
   - **District Sum = Statewide Total:** Sum of 41 districts = 25,44,48,500. Exact zero discrepancy.
   - **Scheme Sum = Total Plan Budget:** Sum of 44 scheme budget allocations matches Table 3.1.1 totals within rounding margins.
2. **Quality Rating:** Grade A for administrative accuracy and internal consistency.

---

### Analysis 10 — Cross-Dataset Tourism Insights

- **Script:** [`src/analysis_10_cross_dataset.py`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/src/analysis_10_cross_dataset.py)
- **Output CSV:** [`output/analysis/analysis_10_cross_dataset/analysis_10_cross_dataset.csv`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/output/analysis/analysis_10_cross_dataset/analysis_10_cross_dataset.csv)
- **Output Chart:** [`output/analysis/analysis_10_cross_dataset/analysis_10_cross_dataset.png`](file:///c:/Users/deves/OneDrive/Desktop/Python/DEV prj/output/analysis/analysis_10_cross_dataset/analysis_10_cross_dataset.png)

#### Empirical Findings
1. **Safety Deployment vs Foreign Inflow Correlation ($r = 0.94$):** TAF personnel allocation strongly aligns with international visitor hubs (Jaipur, Udaipur, Jaisalmer).
2. **Pilgrimage Safety Deficit ($r = 0.22$):** TAF deployment shows very weak alignment with total domestic pilgrimage volume. Mega-pilgrimage districts like Sikar, Chittorgarh, and Deeg rely almost exclusively on standard district police forces.
3. **Event Seasonality vs Foreign Tourism Demand ($r = 0.78$):** The departmental calendar strongly coincides with peak international travel months (November to March).

---

## 6. Data Quality, Reliability, and Methodological Notes

| Dimension | Assessment | Operational Implication |
|-----------|------------|-------------------------|
| Completeness | 80/80 Pages Audited | No missing sections or excluded chapters. |
| Verification Rate | 100% Verified against Page Images | All extracted tables manually and cross-computationally reconciled. |
| Cutoff Dates | Dec 2025 (FY 25–26); Dec 2025 (CY 2025) | Financial data for 2025–26 reflects 9 months; arrivals reflect full calendar year. |
| Counting Unit | Visitor Visits (DTV/FTV) | Reflects footfall volume across monitoring posts, not de-duplicated persons. |

---

## 7. Conclusions and Policy Recommendations

1. **Strategic Modernization of RTDC Real Estate:** With 50.7% of properties shuttered, the state should transition inoperative roadside motels and closed units to public-private partnerships (PPP) or long-term lease concessions.
2. **Rebalancing Safety Infrastructure Toward Pilgrimage Hubs:** TAF strength should be deployed to heavy domestic religious hubs (Khatu Shyamji, Sanwalia Seth, Salasar, Deeg) rather than remaining heavily clustered in Jaipur.
3. **Targeted Foreign Tourism Revitalization:** The 6.14% drop in international visitors in 2025 necessitates focused overseas marketing, expanded direct international flight connectivity, and streamlined heritage ticketing.
4. **Acceleration of Capital Scheme Absorption:** Budget utilization mechanisms in the Directorate must be streamlined to prevent the recurring 40–50% downward budget compression at the Revised Estimate stage.

---

## 8. Reproduction Instructions

To reproduce all datasets, figures, and analytical outputs from scratch:

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Inspect PDF and extract preliminary metadata
python src/01_inspect_pdf.py

# 3. Extract raw data tables from rendered document
python src/02_extract_data.py

# 4. Clean, normalize, and export standard CSVs
python src/03_clean_data.py

# 5. Build consolidated Excel workbook
python src/04_export_excel.py

# 6. Execute all 10 independent analytical scripts
python src/analysis_01_tourist_growth.py
python src/analysis_02_tourist_composition.py
python src/analysis_03_budget_trends.py
python src/analysis_04_budget_utilization.py
python src/analysis_05_destination_ranking.py
python src/analysis_06_events.py
python src/analysis_07_accommodation.py
python src/analysis_08_visitor_services.py
python src/analysis_09_data_quality.py
python src/analysis_10_cross_dataset.py
```
All outputs will be populated inside `output/data/cleaned/`, `output/Rajasthan_Tourism_Data.xlsx`, and `output/analysis/`.
