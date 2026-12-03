# Project Progress & Data Processing Report: Rajasthan Tourism Analytics (`DEV Project`)

**Source Document:** `Pragati_Prativedan_Inner_Page_2025_01_raw report.pdf` (*Pragati Prativedan 2025–26*, Department of Tourism, Government of Rajasthan — 80 physical pages)  
**Deliverables Location:** `output/` (`output/data/`, `output/analysis/`, `output/page_images/`, `output/Rajasthan_Tourism_Data.xlsx`, `output/Rajasthan_Tourism_Analysis_Report.md`)

---

## 1. Executive Summary of Work Completed

This project implements an end-to-end, reproducible Python pipeline (`pymupdf`, `pdfplumber`, `pandas`, `numpy`, `matplotlib`, `openpyxl`) to extract, clean, reconcile, consolidate, and analyze official Rajasthan tourism statistics from *Pragati Prativedan 2025–26*.

### Completed Milestones
1. **PDF Inspection & 80-Page Rasterization (`src/01_inspect_pdf.py`)**
   - Inspected all 80 pages of the Hindi PDF. Because the source file uses vector-outlined typography (fonts converted to Bézier path curves) and embedded color plates, conventional text extractors yield zero native text on tabular pages.
   - Generated a preliminary page inventory, raw text dump (`extracted_text_all_pages.json`), and 80 full-resolution 150 DPI page renders (`output/page_images/page_01.png` through `page_80.png`).
2. **Multi-Table Raw Extraction (`src/02_extract_data.py`)**
   - Catalogued all 80 PDF pages into `page_inventory.csv` and transcribed verified tables into **17 raw CSV files** in `output/data/raw/` (plus 1 JSON text dump, 18 files total).
   - Preserved original source units (₹ Lakhs, visits, percentages) and enforced a **zero synthetic imputation policy** (leaving baseline 1971 growth rates and unfinalized 2025–26 Revised Estimates as `NaN`).
3. **Data Cleaning, Normalization & KPI Derivation (`src/03_clean_data.py`)**
   - Standardized column naming, parsed calendar dates, filtered token budget heads (`<= ₹0.05 Lakh`) out of percentage utilization ratios, computed derived shares/growth/utilization fields, and exported **14 cleaned CSV files** to `output/data/cleaned/`.
4. **Consolidated Multi-Sheet Excel Repository (`src/04_export_excel.py`)**
   - Generated `output/Rajasthan_Tourism_Data.xlsx` with **16 formatted worksheets**: 4 governance/documentation tabs (`README`, `Data_Dictionary`, `Source_References` mapping original Hindi headings and PDF pages, and `Data_Quality`) plus 12 cleaned data tabs.
5. **Ten Exploratory & Reconciliation Analyses (`src/analysis_01_*.py` – `src/analysis_10_*.py`)**
   - Executed 10 standalone Python scripts producing **30 analytical output files** under `output/analysis/` (10 summary CSVs, 10 Matplotlib 300-DPI PNG visualizations, and 10 `.txt` findings files) and synthesized the empirical results in `output/Rajasthan_Tourism_Analysis_Report.md`.

---

## 2. End-to-End Data Processing Pipeline

```text
Source PDF (80 pages, vector-outlined Hindi)
   │
   ▼  [Step 1] src/01_inspect_pdf.py
   ├─► output/data/raw/preliminary_page_inventory.csv
   ├─► output/data/raw/extracted_text_all_pages.json
   └─► output/page_images/page_01.png .. page_80.png (80 PNGs @ 150 DPI)
   │
   ▼  [Step 2] src/02_extract_data.py
   └─► output/data/raw/*.csv  (17 raw CSVs preserving source units & NaNs)
   │
   ▼  [Step 3] src/03_clean_data.py
   └─► output/data/cleaned/*.csv  (14 standardized CSVs with derived KPIs)
   │
   ├──► [Step 4] src/04_export_excel.py ──► output/Rajasthan_Tourism_Data.xlsx (16 sheets)
   │
   └──► [Step 5] src/analysis_01..10_*.py ──► output/analysis/analysis_01..10_*/ (30 files)
```

### Key Transformation Rules Applied During Cleaning (`src/03_clean_data.py`)
- **Schema Normalization:** Lowercased and snake-cased column headers (e.g., `page_inventory.csv`, `tourist_arrivals.csv`).
- **Share & Growth Calculations:**
  - Historical shares: `domestic_share_pct` and `foreign_share_pct` computed as component ÷ total × 100 (rounded to 2 decimals).
  - District YoY growth: `growth_total_pct`, `growth_domestic_pct`, and guarded `growth_foreign_pct` (computed only where `foreign_2024 > 0`, otherwise `NaN`), plus `state_share_2025_pct`.
- **Budget Utilization Guards:**
  - Macro budget (`tourism_budget_expenditure.csv`): `utilization_re_pct` and `utilization_be_pct` computed only where the denominator is non-null and `> 0`.
  - Scheme-level budget (`tourism_schemes_budget.csv`): Utilization percentages computed only where `re_2024_25_lakh > 0.05` or `be_2025_26_lakh > 0.05` to avoid dividing by ₹0.01 Lakh token accounting provisions.
- **Unit & Date Standardization:**
  - `tourist_destinations.csv`: Converted `annual_visitors_midpoint` (raw counts) into `annual_visitors_in_lakh` (`midpoint / 100000.0`).
  - `tourism_events.csv`: Parsed `start_date` and `end_date` with `pd.to_datetime` and derived inclusive `duration_days = (end_date - start_date).dt.days + 1`.
- **Operational & Staffing Ratios:**
  - `accommodation_units_inventory.csv`: Derived `operational_share_pct` and `closed_share_pct` per unit type.
  - `tourist_assistance_services.csv`: Derived `security_guards_share_pct` (guards ÷ unit strength) and `statewide_share_pct` (unit strength ÷ 250 total personnel).

---

## 3. Detailed Inventory of Cleaned Datasets (`output/data/cleaned/`)

All 14 cleaned CSV files are summarized below with their exact row counts, column counts, time spans, attributes, units, and missing-value behavior.

### Summary Table

| # | Cleaned File | Rows | Cols | Time Span / Coverage | Source PDF Pages |
|---:|---|---:|---:|---|---|
| 1 | `tourist_arrivals.csv` | 55 | 9 | CY 1971 – 2025 (55 annual records) | Pages 74–75 (App. III) |
| 2 | `tourist_arrivals_monthly.csv` | 12 | 11 | CY 2024 & 2025 (Jan – Dec, 12 months) | Page 71 (App. I) |
| 3 | `tourist_arrivals_district.csv` | 41 | 13 | CY 2024 & 2025 (all 41 districts) | Pages 72–73 (App. II) |
| 4 | `tourism_budget_expenditure.csv` | 18 | 8 | FY 2020–21 to 2025–26 (Dec 2025 cutoff) | Pages 18, 26 (Sec. 3.1, 7.2) |
| 5 | `tourism_schemes_budget.csv` | 44 | 9 | FY 2024–25 & 2025–26 (Dec 2025 cutoff) | Pages 19–20 (Sec. 3.2) |
| 6 | `tourist_destinations.csv` | 48 | 11 | 2025–26 snapshot (42 Fairs + 6 Infra projects) | Pages 25, 65–66 |
| 7 | `accommodation_data.csv` | 6 | 6 | FY 2020–21 to 2025–26 (Dec 2025 cutoff) | Page 58 (Ch. B) |
| 8 | `accommodation_units_inventory.csv` | 11 | 7 | 2025–26 snapshot (75 RTDC units across 11 types) | Page 58 (Ch. B) |
| 9 | `accommodation_financials.csv` | 17 | 5 | FY 2024–25 & 2025–26 (Dec 2025 cutoff) | Page 62 (Ch. B) |
| 10 | `tourism_events.csv` | 103 | 8 | CY 2025 (`2025-01-04` to `2025-12-31`) | Pages 32–35 (Sec. 8.2) |
| 11 | `tourist_assistance_services.csv` | 19 | 10 | 2024–25 / 2025–26 snapshot (19 TAF units) | Page 46 (Sec. 15.2) |
| 12 | `taf_enforcement_cases.csv` | 4 | 3 | FY 2022–23 to 2025–26 (Dec 2025 cutoff) | Page 47 (Sec. 15.4.1) |
| 13 | `page_inventory.csv` | 80 | 6 | PDF Pages 1 – 80 (covers 1971–2026) | Pages 1–80 |
| 14 | `data_quality_log.csv` | 10 | 4 | Document-wide audit (10 dataset checks) | Full Document |

---

### Dataset-by-Dataset Schema & Attribute Details

#### 1. `tourist_arrivals.csv`
- **Rows × Cols:** 55 rows × 9 columns
- **Time Span:** Calendar Years `1971` to `2025` (uninterrupted 55-year annual series)
- **Attributes:**
  - `year` (int): Calendar year (`1971`–`2025`)
  - `domestic_tourists` (int): Domestic tourist visits (DTV)
  - `foreign_tourists` (int): Foreign tourist visits (FTV)
  - `total_tourists` (int): Total visits (`domestic + foreign`)
  - `growth_rate_domestic_pct` (float): YoY % change in domestic visits
  - `growth_rate_foreign_pct` (float): YoY % change in foreign visits
  - `growth_rate_total_pct` (float): YoY % change in total visits
  - `domestic_share_pct` (float, derived): Domestic % of total visits
  - `foreign_share_pct` (float, derived): Foreign % of total visits
- **Missingness:** 3 missing cells (the three YoY growth rate columns for baseline year `1971`).

#### 2. `tourist_arrivals_monthly.csv`
- **Rows × Cols:** 12 rows × 11 columns
- **Time Span:** Calendar Years `2024` and `2025`, `January` through `December` (full 12 months)
- **Attributes:** `month_hindi` (str), `month` (str), `domestic_2025` (int), `foreign_2025` (int), `total_2025` (int), `domestic_2024` (int), `foreign_2024` (int), `total_2024` (int), `growth_domestic_pct` (float), `growth_foreign_pct` (float), `growth_total_pct` (float)
- **Missingness:** 0 missing values. Sum across 12 months equals `25,44,48,500` in 2025.

#### 3. `tourist_arrivals_district.csv`
- **Rows × Cols:** 41 rows × 13 columns
- **Time Span:** Calendar Years `2024` and `2025` across all 41 administrative districts of Rajasthan
- **Attributes:** `s_no` (int), `district` (str), `district_hindi` (str), `domestic_2025` (int), `foreign_2025` (int), `domestic_2024` (int), `foreign_2024` (int), `total_2025` (int), `total_2024` (int), `growth_total_pct` (float, derived), `growth_domestic_pct` (float, derived), `growth_foreign_pct` (float, derived), `state_share_2025_pct` (float, derived)
- **Missingness:** 0 missing values (`Balotra` recorded `foreign_2025 = 0` vs. `38` in 2024, yielding `-100.0%`). Sum across all 41 districts equals `25,44,48,500` in 2025.

#### 4. `tourism_budget_expenditure.csv`
- **Rows × Cols:** 18 rows × 8 columns
- **Time Span:** Financial Years `2020-21` to `2025-26` (6 years × 3 categories: `Plan (Ayojana)`, `Non-Plan (Ayojana Bhinn)`, `Promotion & Marketing`; note `Promotion & Marketing` is a sub-scheme of Plan)
- **Attributes:** `financial_year` (str), `budget_category` (str), `budget_estimate_lakh` (float, ₹ Lakhs), `revised_estimate_lakh` (float, ₹ Lakhs), `actual_expenditure_lakh` (float, ₹ Lakhs), `reporting_status` (str: `Actuals`, `Actuals (Sub-scheme of Plan)`, or `Expenditure up to Dec 2025`), `utilization_re_pct` (float, derived), `utilization_be_pct` (float, derived)
- **Missingness:** 6 missing cells (`revised_estimate_lakh` and `utilization_re_pct` for the three `2025-26` rows, as RE was not finalized at publication).

#### 5. `tourism_schemes_budget.csv`
- **Rows × Cols:** 44 rows × 9 columns
- **Time Span:** Financial Years `2024-25` (completed) and `2025-26` (BE + expenditure up to Dec 2025) across 44 Plan scheme budget heads
- **Attributes:** `scheme_id` (int, 1–44), `scheme_name` (str), `be_2024_25_lakh` (float), `re_2024_25_lakh` (float), `exp_2024_25_lakh` (float), `be_2025_26_lakh` (float), `exp_2025_26_lakh` (float), `utilization_2024_25_re_pct` (float, derived), `utilization_2025_26_be_pct` (float, derived)
- **Missingness:** 28 missing cells (14 nulls in `utilization_2024_25_re_pct` and 14 nulls in `utilization_2025_26_be_pct` where budget provisions were `<= ₹0.05 Lakh`, such as `₹0.01 Lakh` token heads or `₹0.00`).

#### 6. `tourist_destinations.csv`
- **Rows × Cols:** 48 rows × 11 columns
- **Time Span / Scope:** 2025–26 Mela Authority estimates & Central Infrastructure sanctions (21 Category A fairs from PDF p. 65, 21 Category B fairs from PDF p. 66, and 6 SASCI / Swadesh Darshan 2.0 projects from PDF p. 25)
- **Attributes:** `destination_name` (str), `destination_name_hindi` (str), `site_location` (str), `district` (str), `mela_category` (str: `A`, `B`, `Infrastructure Project`), `registration_status` (str: `Registered`, `Unregistered`, `SASCI Approved`, `Swadesh Darshan 2.0`), `estimated_visitors_raw` (str: visitor range or ₹ Cr project cost), `annual_visitors_midpoint` (float, persons), `weekly_visitors_midpoint` (float, persons), `source_page` (str), `annual_visitors_in_lakh` (float, derived)
- **Missingness:** `weekly_visitors_midpoint` is populated only for the 21 Category A fairs (null for the remaining 27 rows); `annual_visitors_midpoint` and `annual_visitors_in_lakh` are null for the 6 infrastructure project rows.

#### 7. `accommodation_data.csv`
- **Rows × Cols:** 6 rows × 6 columns
- **Time Span:** Financial Years `2020-21` to `2025-26` (2025–26 reflects status up to Dec 2025)
- **Attributes:** `financial_year` (str), `room_occupancy_pct` (float), `bed_occupancy_pct` (float), `tourist_arrivals_lakh` (float, Lakh guests in RTDC units), `lettable_rooms` (int, `713`), `bed_capacity` (int, `1462`)
- **Missingness:** 0 missing values.

#### 8. `accommodation_units_inventory.csv`
- **Rows × Cols:** 11 rows × 7 columns
- **Time Span / Scope:** 2025–26 operational inventory of all 75 RTDC properties across 11 unit categories (`Hotels`, `Motels`, `Cafeteria`, `Yatrika`, `Janta Awas Griha`, `Palace on Wheels`, `Central Vista New Delhi`, `Transport Unit`, `Gandhi Vatika Jaipur`, `Mavtha Cafeteria Amber`, `Package Tour Unit`)
- **Attributes:** `unit_type` (str), `operated_by_corporation` (int), `on_lease_license` (int), `closed_units` (int), `total_units` (int), `operational_share_pct` (float, derived), `closed_share_pct` (float, derived)
- **Missingness:** 0 missing values (Totals: 30 operated, 7 leased/licensed, 38 closed, 75 total).

#### 9. `accommodation_financials.csv`
- **Rows × Cols:** 17 rows × 5 columns
- **Time Span:** Financial Years `2024-25` (full year) and `2025-26` (up to Dec 2025) across 17 RTDC accounting heads (`Accommodation (Awas)`, `Food (Bhojan)`, `Bar`, `Palace on Wheels`, `IMFL Shops`, `Head Office & Admin`, etc.)
- **Attributes:** `department_head` (str), `income_2024_25_lakh` (float), `expenditure_2024_25_lakh` (float), `income_2025_26_lakh` (float), `expenditure_2025_26_lakh` (float)
- **Missingness:** 0 missing values.

#### 10. `tourism_events.csv`
- **Rows × Cols:** 103 rows × 8 columns
- **Time Span:** Calendar Year `2025`, spanning `2025-01-04` to `2025-12-31`
- **Attributes:** `event_id` (int, 1–103), `event_name` (str), `location_district` (str), `start_date` (date `YYYY-MM-DD`), `end_date` (date `YYYY-MM-DD`), `month` (str, includes 2 span labels `July-August` and `October-November`), `event_type` (str), `duration_days` (int, derived, 1 to 17 days)
- **Missingness:** 0 missing values.

#### 11. `tourist_assistance_services.csv`
- **Rows × Cols:** 19 rows × 10 columns
- **Time Span / Scope:** 2024–25 / 2025–26 sanctioned & deployed Tourist Assistance Force (TAF) across 19 district units (250 total personnel)
- **Attributes:** `s_no` (int, 1–19), `district_unit` (str), `coordinator` (int), `supervisor` (int), `steno_pa` (int), `clerk` (int), `security_guards` (int), `total_strength` (int), `security_guards_share_pct` (float, derived), `statewide_share_pct` (float, derived)
- **Missingness:** 0 missing values.

#### 12. `taf_enforcement_cases.csv`
- **Rows × Cols:** 4 rows × 3 columns
- **Time Span:** Financial Years `2022-23` to `2025-26` (2025–26 provisional through Dec 2025)
- **Attributes:** `financial_year` (str), `tout_cases_registered` (int: `234`, `335`, `603`, `436`), `reporting_period` (str)
- **Missingness:** 0 missing values.

#### 13. `page_inventory.csv`
- **Rows × Cols:** 80 rows × 6 columns
- **Time Span / Scope:** Complete structural index of PDF pages `1` through `80`
- **Attributes:** `pdf_page_number` (int), `section_or_table_title` (str), `data_category` (str), `reporting_period` (str), `extraction_method` (str), `extraction_confidence` (str)
- **Missingness:** 0 missing values.

#### 14. `data_quality_log.csv`
- **Rows × Cols:** 10 rows × 4 columns
- **Time Span / Scope:** Document-level QA audit log across 10 datasets
- **Attributes:** `dataset` (str), `issue_category` (str), `description` (str), `status` (str: `Verified`, `Flagged`, `Documented`)
- **Missingness:** 0 missing values.

*(Additional raw-only tables in `output/data/raw/` not duplicated into `cleaned/`: `foreign_tourist_india_rajasthan_raw.csv` [1990–2025 comparative India FTA vs. Rajasthan FTV] and `rshcl_financials_raw.csv` [Rajasthan State Hotel Corporation Ltd. 2024–25 & 2025–26 summary].)*

---

## 4. How the Cleaned Data Is Processed for Analysis (`analysis_01` – `analysis_10`)

| Script | Cleaned Input(s) | Processing & Analytical Methods | Outputs Generated |
|---|---|---|---|
| `analysis_01_tourist_growth.py` | `tourist_arrivals.csv`, `tourist_arrivals_monthly.csv` | Computes `.diff()` for annual changes (`abs_change_total/domestic/foreign`), filters 2015–2025 trend, locates `idxmax`/`idxmin` YoY shifts. | `analysis_01_tourist_growth.csv`, `.png`, `_findings.txt` |
| `analysis_02_tourist_composition.py` | `tourist_arrivals.csv`, `tourist_arrivals_monthly.csv` | Extracts milestone years (1971–2025) for structural share shifts and calculates monthly 2025 domestic/foreign shares to evaluate seasonality. | `analysis_02_tourist_composition.csv`, `.png`, `_findings.txt` |
| `analysis_03_budget_trends.py` | `tourism_budget_expenditure.csv` | Filters `Plan`, `Non-Plan`, and `Promotion & Marketing`, converts ₹ Lakhs to ₹ Crores (`/ 100.0`), and plots BE vs. Actuals. | `analysis_03_budget_trends.csv`, `.png`, `_findings.txt` |
| `analysis_04_budget_utilization.py` | `tourism_budget_expenditure.csv`, `tourism_schemes_budget.csv` | Compares Plan vs. Non-Plan % of RE (2020–21 to 2024–25) and filters `re_2024_25_lakh >= 50.0` to rank substantive scheme execution rates. | `analysis_04_budget_utilization.csv`, `.png`, `_findings.txt` |
| `analysis_05_destination_ranking.py` | `tourist_arrivals_district.csv`, `tourist_destinations.csv` | Sorts all 41 districts by `total_2025` and `foreign_2025`; separately ranks Mela sites with non-null `annual_visitors_in_lakh`. | `analysis_05_destination_ranking.csv`, `.png`, `_findings.txt` |
| `analysis_06_events.py` | `tourism_events.csv` | Reindexes monthly event counts across Jan–Dec (`month_order`) and extracts `primary_district` (splitting on `,` and `/`). | `analysis_06_events_summary.csv`, `_monthly.png`, `analysis_06_findings.txt` |
| `analysis_07_accommodation.py` | `accommodation_data.csv`, `accommodation_units_inventory.csv`, `tourist_destinations.csv` | Sums operated/leased/closed RTDC units (30 / 7 / 38 = 75) and plots 6-year room & bed occupancy trajectories. | `analysis_07_accommodation_summary.csv`, `_trends.png`, `analysis_07_findings.txt` |
| `analysis_08_visitor_services.py` | `tourist_assistance_services.csv`, `taf_enforcement_cases.csv`, `tourist_arrivals_district.csv` | Aggregates TAF staffing (250 total, 234 guards) across 19 units and plots anti-tout cases (2022–23 to 2025–26). | `analysis_08_visitor_services.csv`, `.png`, `_findings.txt` |
| `analysis_09_data_quality.py` | 10 cleaned CSVs | Computes cell-level completeness % and verifies 3 mathematical reconciliations: 12-month sum = annual total (`25,44,48,500`), 41-district sum = annual total (`25,44,48,500`), and 44-scheme sum ≈ Plan budget (`< 1.0` lakh diff). | `analysis_09_data_quality.csv`, `.png`, `_findings.txt` |
| `analysis_10_cross_dataset.py` | `tourist_arrivals.csv`, `tourism_budget_expenditure.csv`, `tourist_arrivals_district.csv`, `tourist_assistance_services.csv`, `tourist_arrivals_monthly.csv`, `tourism_events.csv` | Joins Plan expenditure to calendar years (`financial_year[:4]`), maps 19 TAF units to districts, merges monthly events with monthly arrivals, and computes Pearson correlations ($r = 0.94$ TAF vs. foreign visits; $r = 0.22$ TAF vs. total visits; $r = 0.78$ events vs. foreign arrivals). | `analysis_10_cross_dataset.csv`, `.png`, `analysis_10_cross_dataset.txt` |

---

## 5. Observed Caveats & Documentation Notes

1. **Provisional Reporting Cutoff:** FY 2025–26 budget actuals, RTDC occupancy/financials, and TAF enforcement counts reflect 9-month cumulative data through **December 2025** (with 2025–26 Revised Estimates unfinalized).
2. **Visit Counting Methodology:** Visitor statistics measure recorded **tourist visits (DTV/FTV)** across reception centres and checkpoints, not de-duplicated unique individuals; Mela Authority figures are administrative estimates in ranges converted to midpoints.
3. **Minor Metadata Discrepancy in Existing Docs:** `output/Rajasthan_Tourism_Analysis_Report.md` states `108 rows` for `tourist_destinations.csv`, whereas the actual generated CSV has **48 rows** (42 Category A/B fairs + 6 infrastructure projects; Category C fairs on PDF pages 67–69 are indexed in `page_inventory.csv` rather than tabulated in the CSV).
4. **Git Conflict Markers in `README.md`:** `README.md` contains unresolved Git merge conflict markers (`<<<<<<< HEAD`, `=======`, `>>>>>>>`) at line 1 and lines 127–129.
