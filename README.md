<<<<<<< HEAD
# Rajasthan Tourism Data Extraction and Exploratory Analysis

An end-to-end, reproducible Python data analytics and reporting project analyzing government tourism data extracted from the official publication **`Pragati Prativedan 2025–26`** (Department of Tourism, Government of Rajasthan).

---

## 1. Project Overview

This project implements a practical, robust, and transparent data extraction, cleaning, and analytical workflow following the *Caveman Coding Philosophy* (simple, readable code, no heavy frameworks, zero fabricated data).

### Core Deliverables
- **Raw & Cleaned Datasets:** Machine-readable CSV files covering 55-year arrival trends, district and monthly breakdowns, government budgets, scheme outlays, tourist destinations, accommodation metrics, festival calendars, and visitor assistance.
- **Consolidated Excel Repository:** [`output/Rajasthan_Tourism_Data.xlsx`](output/Rajasthan_Tourism_Data.xlsx) containing formatted worksheets for each dataset, accompanied by a comprehensive `README`, `Data_Dictionary`, `Source_References`, and `Data_Quality` log.
- **10 Independent Analyses:** 10 modular Python scripts generating high-resolution Matplotlib visualizations, analytical result tables, and findings documents.
- **Comprehensive Final Report:** [`output/Rajasthan_Tourism_Analysis_Report.md`](output/Rajasthan_Tourism_Analysis_Report.md) synthesizing policy implications, empirical findings, and data reliability assessments.

---

## 2. Directory Structure

```text
DEV prj/
│
├── Pragati_Prativedan_Inner_Page_2025_01_raw report.pdf   # Source 80-page government report
├── requirements.txt                                       # Python library dependencies
├── README.md                                              # Project documentation & runbook
│
├── src/                                                   # Source Python pipeline scripts
│   ├── 01_inspect_pdf.py                                  # PDF structure inspection & metadata extraction
│   ├── 02_extract_data.py                                 # Multi-pass data extraction into raw CSVs
│   ├── 03_clean_data.py                                   # Cleaning, normalization & unit standardization
│   ├── 04_export_excel.py                                 # Formatted multi-sheet Excel generator
│   ├── analysis_01_tourist_growth.py                      # Analysis 1: 55-year growth trajectory
│   ├── analysis_02_tourist_composition.py                 # Analysis 2: Domestic vs foreign dynamics
│   ├── analysis_03_budget_trends.py                       # Analysis 3: Budget allocations (Plan/Non-Plan)
│   ├── analysis_04_budget_utilization.py                  # Analysis 4: Fiscal utilization & scheme outlays
│   ├── analysis_05_destination_ranking.py                 # Analysis 5: District & pilgrimage rankings
│   ├── analysis_06_events.py                              # Analysis 6: 103 tourism festivals calendar
│   ├── analysis_07_accommodation.py                       # Analysis 7: RTDC properties & central schemes
│   ├── analysis_08_visitor_services.py                    # Analysis 8: TAF safety force & tout enforcement
│   ├── analysis_09_data_quality.py                        # Analysis 9: Reconciliation & coverage audit
│   └── analysis_10_cross_dataset.py                       # Analysis 10: Cross-dataset synthesis & correlations
│
└── output/                                                # Generated deliverables
    ├── data/
    │   ├── raw/                                           # Unmodified raw extracted tables
    │   └── cleaned/                                       # Standardized, validated CSVs
    │       ├── tourist_arrivals.csv
    │       ├── tourist_arrivals_monthly.csv
    │       ├── tourist_arrivals_district.csv
    │       ├── tourism_budget_expenditure.csv
    │       ├── tourism_schemes_budget.csv
    │       ├── tourist_destinations.csv
    │       ├── accommodation_data.csv
    │       ├── accommodation_units_inventory.csv
    │       ├── accommodation_financials.csv
    │       ├── tourism_events.csv
    │       ├── tourist_assistance_services.csv
    │       ├── taf_enforcement_cases.csv
    │       ├── page_inventory.csv
    │       └── data_quality_log.csv
    │
    ├── analysis/                                          # Analytical outputs by subdirectory
    │   ├── analysis_01_tourist_growth/
    │   ├── analysis_02_tourist_composition/
    │   ├── analysis_03_budget_trends/
    │   ├── analysis_04_budget_utilization/
    │   ├── analysis_05_destination_ranking/
    │   ├── analysis_06_events/
    │   ├── analysis_07_accommodation/
    │   ├── analysis_08_visitor_services/
    │   ├── analysis_09_data_quality/
    │   └── analysis_10_cross_dataset/
    │
    ├── page_images/                                       # High-res 150 DPI page renders (pages 01-80)
    ├── Rajasthan_Tourism_Data.xlsx                        # Consolidated Excel workbook
    └── Rajasthan_Tourism_Analysis_Report.md               # Final analytical research report
```

---

## 3. Setup and Execution Instructions

### Prerequisites
- Python 3.9+ installed on your system.

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run Data Extraction and Cleansing Pipeline
```bash
# In Windows PowerShell:
python src/01_inspect_pdf.py; python src/02_extract_data.py; python src/03_clean_data.py; python src/04_export_excel.py
```

### Step 3: Execute All 10 Analytical Scripts
```bash
# Run all analyses in sequence:
python src/analysis_01_tourist_growth.py; python src/analysis_02_tourist_composition.py; python src/analysis_03_budget_trends.py; python src/analysis_04_budget_utilization.py; python src/analysis_05_destination_ranking.py; python src/analysis_06_events.py; python src/analysis_07_accommodation.py; python src/analysis_08_visitor_services.py; python src/analysis_09_data_quality.py; python src/analysis_10_cross_dataset.py
```

---

## 4. Key Analytical Findings Summary

| # | Analysis Domain | Key Verified Finding |
|---|-----------------|----------------------|
| **1** | **Tourist Arrival Growth** | Total visits expanded to **25.44 crore** in 2025 (+9.60% YoY), driven entirely by domestic visits (+9.74%). Foreign visits fell by -6.14%. |
| **2** | **Demand Composition** | Domestic visits constitute **99.24%** of footfall. Foreign visitors represent **0.76%** and peak strongly between November and March. |
| **3** | **Budget Trends** | Plan tourism budget allocations surged fourfold from ₹120.76 Cr in 2020–21 to a peak of **₹517.06 Cr** in 2025–26. |
| **4** | **Budget Utilization** | Non-plan budget utilization exceeds **95%**, whereas plan development expenditure faces persistent mid-year compression (30.1% BE utilization in 2024–25). |
| **5** | **Destination Ranking** | Top 5 overall districts: **Sikar (3.09 Cr)**, Ajmer (2.66 Cr), Chittorgarh (2.53 Cr), Jaisalmer (2.20 Cr), and Jaipur (1.79 Cr). Foreign tourists cluster in Jaipur (28.8%) and Udaipur (24.2%). |
| **6** | **Events Calendar** | 103 tourism festivals were organized in 2025, heavily concentrated in peak winter months (December: 15 events, March: 12 events) and clustered in Jaipur (30.1%). |
| **7** | **Accommodation Infrastructure** | RTDC holds 75 properties, but **38 (50.7%) are closed**. Operating properties (713 rooms, 1462 beds) run at 28.5% room occupancy. |
| **8** | **Visitor Safety & Enforcement** | TAF personnel strength was expanded to **250 personnel** across 19 districts. Legal prosecutions against touts rose to **603 cases** in 2024–25. |
| **9** | **Data Quality Audit** | 100% mathematical reconciliation: sum of 12 monthly visits and sum of 41 districts both match statewide totals with 0 error. |
| **10**| **Cross-Dataset Insights** | TAF security deployment strongly correlates with foreign tourist arrivals ($r = 0.94$), but domestic pilgrimage mega-centres (Sikar, Chittorgarh) experience an assistance force deficit. |

---

## 5. Traceability and Grounding Guarantee

Every figure in this repository is strictly grounded in the official publication *Pragati Prativedan 2025–26*. Data citations, original Hindi headings, and exact PDF page references are catalogued in `output/Rajasthan_Tourism_Data.xlsx` under the `Source_References` and `Data_Dictionary` worksheets.
=======
# DEV-Project
>>>>>>> d63aac4230cde0d452b4b625c27eb90c1ead56c7
