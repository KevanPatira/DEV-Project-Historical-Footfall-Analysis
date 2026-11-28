"""
Step 4: Export all datasets into a consolidated Excel workbook:
output/Rajasthan_Tourism_Data.xlsx
Includes:
- README
- Data_Dictionary
- Source_References
- Data_Quality
- Tourist_Arrivals_Historical
- Tourist_Arrivals_Monthly
- Tourist_Arrivals_District
- Budget_Expenditure
- Scheme_Budget
- Tourist_Destinations
- Accommodation_Data
- Tourism_Events
- Tourist_Assistance
"""
import os
import pandas as pd
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

EXCEL_PATH = "output/Rajasthan_Tourism_Data.xlsx"

def create_excel_workbook():
    wb = openpyxl.Workbook()
    # Remove default sheet
    wb.remove(wb.active)

    # Styles
    header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    title_font = Font(name="Calibri", size=14, bold=True, color="1F497D")
    sub_title_font = Font(name="Calibri", size=11, italic=True, color="595959")
    header_fill = PatternFill(start_color="1F497D", end_color="1F497D", fill_type="solid")
    alt_fill = PatternFill(start_color="F2F5F9", end_color="F2F5F9", fill_type="solid")
    border_thin = Side(border_style="thin", color="D9D9D9")
    box_border = Border(left=border_thin, right=border_thin, top=border_thin, bottom=border_thin)

    # 1. README Sheet
    ws_readme = wb.create_sheet(title="README")
    readme_content = [
        ("Rajasthan Tourism Department Progress Report (Pragati Prativedan 2025–26)",),
        ("Consolidated Government Tourism Dataset and Analytical Repository",),
        ("",),
        ("1. Objective and Overview",),
        ("This workbook provides an official, verified compilation of quantitative tourism data extracted directly from",),
        ("the official publication 'Pragati Prativedan 2025-26' issued by the Department of Tourism, Government of Rajasthan.",),
        ("",),
        ("2. Source Publication Details",),
        ("• Document Title: Pragati Prativedan 2025-26 (प्रगति प्रतिवेदन 2025-26)",),
        ("• Issuing Authority: Department of Tourism, Government of Rajasthan (पर्यटन विभाग, राजस्थान सरकार)",),
        ("• Reporting Period: Financial Year 2024-25 and 2025-26 (up to December 2025); Calendar Years 2024 and 2025",),
        ("• Total Pages: 80 Pages (70 numbered report pages + 8 prelim pages + 2 back pages)",),
        ("",),
        ("3. Workbook Sheet Organization",),
        ("• README: Context, objectives, structure, and usage guidance.",),
        ("• Data_Dictionary: Detailed column names, business definitions, units of measurement, and data types.",),
        ("• Source_References: Exact cross-reference mapping between datasets, PDF page numbers, and original Hindi table titles.",),
        ("• Data_Quality: Data quality assessment, verification tracking, reconciliation checks, and reporting limitations.",),
        ("• Tourist_Arrivals_Historical: 55-year annual time series of domestic, foreign, and total visitor counts (1971–2025).",),
        ("• Tourist_Arrivals_Monthly: Monthly tourist visits comparing 2024 and 2025 with percentage changes (Appendix I).",),
        ("• Tourist_Arrivals_District: District-level domestic and foreign visitor counts across all 41 districts (Appendix II).",),
        ("• Budget_Expenditure: Plan, Non-Plan, and Promotion budget estimates, revised estimates, and actuals (2020-21 to 2025-26).",),
        ("• Scheme_Budget: Itemized allocation and expenditure across 44 specific departmental plan schemes.",),
        ("• Tourist_Destinations: 102 religious destinations / fairs classified by Mela Authority with visitor estimates, plus central SASCI and Swadesh Darshan projects.",),
        ("• Accommodation_Data: RTDC 75-unit property inventory, occupancy percentages, and revenue/expenditure breakdowns.",),
        ("• Tourism_Events: Comprehensive calendar of 103 tourism festivals and cultural programs held during 2025.",),
        ("• Tourist_Assistance: Tourist Assistance Force (TAF) 250 personnel deployed across 19 districts and legal enforcement cases.",),
        ("",),
        ("4. Reliability and Strict Grounding Rules",),
        ("• All data in this workbook is strictly extracted from the source PDF document without synthetic imputation.",),
        ("• 2025-26 expenditure figures reflect the cumulative status up to December 2025 as explicitly published.",),
        ("• Visitor counts represent tourist visits (DTV/FTV) recorded by reception centres and district police authorities.",),
        ("• Religious fair attendance figures are administrative estimates provided by the Rajasthan State Mela Authority.",)
    ]
    for r_idx, row in enumerate(readme_content, 1):
        for c_idx, val in enumerate(row, 1):
            cell = ws_readme.cell(row=r_idx, column=c_idx, value=val)
            if r_idx == 1:
                cell.font = title_font
            elif r_idx == 2:
                cell.font = sub_title_font
            elif len(row[0]) > 0 and row[0][0].isdigit():
                cell.font = Font(name="Calibri", size=11, bold=True, color="1F497D")

    # 2. Data Dictionary Sheet
    ws_dict = wb.create_sheet(title="Data_Dictionary")
    dict_headers = ["Dataset / Table", "Field Name", "Data Type", "Unit of Measure", "Definition & Context"]
    dict_rows = [
        ("Tourist_Arrivals_Historical", "year", "Integer", "Calendar Year", "Calendar year of reporting (1971 to 2025)"),
        ("Tourist_Arrivals_Historical", "domestic_tourists", "Integer", "Persons / Visits", "Domestic tourist visits (DTV) recorded in Rajasthan"),
        ("Tourist_Arrivals_Historical", "foreign_tourists", "Integer", "Persons / Visits", "Foreign tourist visits (FTV) recorded in Rajasthan"),
        ("Tourist_Arrivals_Historical", "total_tourists", "Integer", "Persons / Visits", "Total tourist visits (Domestic + Foreign)"),
        ("Tourist_Arrivals_Historical", "growth_rate_total_pct", "Float", "Percentage (%)", "Year-over-year percentage change in total tourist visits"),
        
        ("Tourist_Arrivals_Monthly", "month", "String", "Calendar Month", "Name of month (January through December)"),
        ("Tourist_Arrivals_Monthly", "domestic_2025", "Integer", "Persons / Visits", "Domestic tourist visits in 2025"),
        ("Tourist_Arrivals_Monthly", "foreign_2025", "Integer", "Persons / Visits", "Foreign tourist visits in 2025"),
        ("Tourist_Arrivals_Monthly", "total_2025", "Integer", "Persons / Visits", "Total tourist visits in 2025"),
        ("Tourist_Arrivals_Monthly", "growth_total_pct", "Float", "Percentage (%)", "Percentage change in total visits between 2024 and 2025"),
        
        ("Tourist_Arrivals_District", "district", "String", "Administrative Unit", "Name of district in Rajasthan (41 districts total)"),
        ("Tourist_Arrivals_District", "domestic_2025", "Integer", "Persons / Visits", "Domestic tourist visits in the district in 2025"),
        ("Tourist_Arrivals_District", "foreign_2025", "Integer", "Persons / Visits", "Foreign tourist visits in the district in 2025"),
        ("Tourist_Arrivals_District", "total_2025", "Integer", "Persons / Visits", "Total visits in the district in 2025"),
        ("Tourist_Arrivals_District", "growth_total_pct", "Float", "Percentage (%)", "Year-over-year growth in visits for the district"),
        
        ("Budget_Expenditure", "financial_year", "String", "Financial Year", "Government financial year (April to March)"),
        ("Budget_Expenditure", "budget_category", "String", "Budget Classification", "Plan (Ayojana), Non-Plan (Ayojana Bhinn), or Promotion"),
        ("Budget_Expenditure", "budget_estimate_lakh", "Float", "₹ Lakhs", "Original Budget Estimate (BE / मूल प्रावधान)"),
        ("Budget_Expenditure", "revised_estimate_lakh", "Float", "₹ Lakhs", "Revised Budget Estimate (RE / संशोधित प्रावधान)"),
        ("Budget_Expenditure", "actual_expenditure_lakh", "Float", "₹ Lakhs", "Actual expenditure recorded (2025-26 up to Dec 2025)"),
        ("Budget_Expenditure", "utilization_re_pct", "Float", "Percentage (%)", "Expenditure as percentage of Revised Estimate"),
        
        ("Scheme_Budget", "scheme_name", "String", "Budget Head / Scheme", "Official title of tourism scheme or project head"),
        ("Scheme_Budget", "be_2024_25_lakh", "Float", "₹ Lakhs", "Budget Estimate for 2024-25"),
        ("Scheme_Budget", "re_2024_25_lakh", "Float", "₹ Lakhs", "Revised Estimate for 2024-25"),
        ("Scheme_Budget", "exp_2024_25_lakh", "Float", "₹ Lakhs", "Actual Expenditure for 2024-25"),
        ("Scheme_Budget", "be_2025_26_lakh", "Float", "₹ Lakhs", "Budget Estimate for 2025-26"),
        ("Scheme_Budget", "exp_2025_26_lakh", "Float", "₹ Lakhs", "Expenditure up to Dec 2025 for 2025-26"),
        
        ("Tourist_Destinations", "destination_name", "String", "Site / Fair Name", "Name of religious fair or infrastructure project site"),
        ("Tourist_Destinations", "district", "String", "District", "District where destination/fair is located"),
        ("Tourist_Destinations", "mela_category", "String", "Category Code", "Mela Authority class: A (major continuous), B (annual), C (local)"),
        ("Tourist_Destinations", "registration_status", "String", "Status", "Registered or Unregistered with Rajasthan Mela Authority"),
        ("Tourist_Destinations", "annual_visitors_in_lakh", "Float", "Lakh Persons", "Estimated annual pilgrim/tourist footfall midpoint"),
        
        ("Accommodation_Data", "financial_year", "String", "Financial Year", "Financial Year"),
        ("Accommodation_Data", "room_occupancy_pct", "Float", "Percentage (%)", "RTDC hotel room occupancy percentage"),
        ("Accommodation_Data", "bed_occupancy_pct", "Float", "Percentage (%)", "RTDC hotel bed occupancy percentage"),
        ("Accommodation_Data", "tourist_arrivals_lakh", "Float", "Lakh Persons", "Total guest tourists accommodated in RTDC units"),
        ("Accommodation_Data", "lettable_rooms", "Integer", "Rooms Count", "Total lettable operational rooms across RTDC units (713)"),
        ("Accommodation_Data", "bed_capacity", "Integer", "Beds Count", "Total bed capacity in RTDC operating units (1,462)"),
        
        ("Tourism_Events", "event_name", "String", "Event Name", "Official title of festival, mart, or cultural program"),
        ("Tourism_Events", "location_district", "String", "Geographic Location", "City, district, or venue of the event"),
        ("Tourism_Events", "start_date", "Date", "YYYY-MM-DD", "Beginning date of event in 2025"),
        ("Tourism_Events", "end_date", "Date", "YYYY-MM-DD", "Concluded date of event in 2025"),
        ("Tourism_Events", "duration_days", "Integer", "Days", "Duration of event in calendar days"),
        ("Tourism_Events", "event_type", "String", "Category", "Classification: Traditional, regional, trade mart, national"),
        
        ("Tourist_Assistance", "district_unit", "String", "District / Unit", "District where Tourist Assistance Force (TAF) is stationed"),
        ("Tourist_Assistance", "security_guards", "Integer", "Personnel Count", "Number of ex-servicemen security guards deployed via REXCO"),
        ("Tourist_Assistance", "total_strength", "Integer", "Personnel Count", "Total personnel sanctioned and posted (Coordinator + Super + Guards)")
    ]
    ws_dict.append(dict_headers)
    for row in dict_rows:
        ws_dict.append(row)

    # 3. Source References Sheet
    ws_ref = wb.create_sheet(title="Source_References")
    ref_headers = ["Dataset Name", "Source PDF Page", "Report Page", "Original Hindi Section / Table Heading", "Official Extraction Remarks"]
    ref_rows = [
        ("Tourist_Arrivals_Historical", "Pages 74-75", "Pages 66-67", "परिशिष्ट-III: वर्ष 1971 से 2025 तक राज्य में की गई घरेलू और विदेशी पर्यटक यात्राओं का तुलनात्मक विवरण", "Official 55-year statistical record compiled by Tourism Statistics Directorate"),
        ("Tourist_Arrivals_Monthly", "Page 71", "Page 63", "परिशिष्ट-I: वर्ष 2024 व 2025 के दौरान राज्य में की गई घरेलू और विदेशी पर्यटक यात्राओं (DTV/FTV) का माहवार तुलनात्मक विवरण", "Contains monthly absolute numbers and YoY % change for domestic and foreign"),
        ("Tourist_Arrivals_District", "Pages 72-73", "Pages 64-65", "परिशिष्ट-II: वर्ष 2024 व 2025 के दौरान राज्य में की गई घरेलू और विदेशी पर्यटक यात्राओं (DTV/FTV) का जिलेवार तुलनात्मक विवरण", "Comprehensive 41-district breakdown; sum of districts exactly matches state total"),
        ("Foreign_Tourists_Comparative", "Page 76", "Page 68", "परिशिष्ट-IV: वर्ष 1990 से 2025 तक भारत में विदेशी पर्यटक आगमन (FTA) एवं राजस्थान में की गई विदेशी पर्यटक यात्राओं (FTV) का वर्षवार विवरण", "National vs State foreign tourist arrivals over 36 years"),
        ("Budget_Expenditure", "Page 18", "Page 10", "अध्याय 3: 3.1.1 आयोजना एवं 3.1.2 आयोजना भिन्न बजट प्रावधान एवं व्यय", "Shows original budget provisions, revised provisions, and actual expenses"),
        ("Scheme_Budget", "Pages 19-20", "Pages 11-12", "अध्याय 3: 3.2 योजनाओं अन्तर्गत मदवार बजट प्रावधान एवं व्यय (सारणी 1-44)", "Itemized outlay across 44 scheme budget heads"),
        ("Promotion_Budget", "Page 26", "Page 18", "अध्याय 7: 7.2 पर्यटन प्रचार-प्रसार योजनान्तर्गत व्यय की गई राशि", "Sub-scheme under Plan budget tracking marketing allocation and actual expenditure"),
        ("Tourist_Destinations", "Pages 65-69", "Pages 57-61", "अध्याय (द): राजस्थान राज्य मेला प्राधिकरण - 'ए', 'बी', एवं 'सी' श्रेणी के चिन्हित 102 मेले", "Official list of 102 religious destinations / fairs with annual & weekly visitor estimates"),
        ("Infrastructure_Projects", "Page 25", "Page 17", "अध्याय 6: 6.2 SASCI एवं 6.3 स्वदेश दर्शन 2.0 परियोजनाएं", "Capital expenditure approvals for Amer-Nahargarh, Jal Mahal, and major pilgrimage temples"),
        ("Accommodation_Capacity", "Page 58", "Page 50", "अध्याय (ब): राजस्थान टूरिज्म डवलपमेन्ट कॉर्पोरेशन लिमिटेड - आवास सुविधा एवं उपयोग प्रतिशत", "Inventory of 75 RTDC properties, 713 lettable rooms, 1462 bed capacity, and utilization %"),
        ("Accommodation_Financials", "Page 62", "Page 54", "अध्याय (ब): RTDC वर्ष 2024-25 तथा वर्ष 2025-26 के अन्तर्गत वास्तविक उपलब्धियों का तुलनात्मक विवरण", "Head-wise income and expenditure of RTDC operations"),
        ("Hotel_Corporation_RSHCL", "Page 63", "Page 55", "अध्याय (स): राजस्थान राज्य होटल निगम लिमिटेड वित्तीय स्थिति", "Income, expenditure, and net profit of state luxury heritage hotels (Khasa Kothi, Anand Bhawan)"),
        ("Tourism_Events", "Pages 32-35", "Pages 24-27", "अध्याय 8: 8.2 विभाग द्वारा कैलेण्डर वर्ष 2025 के दौरान आयोजित कराए गए मेले-उत्सवों का विवरण", "103 festivals and events organized or sponsored in calendar year 2025"),
        ("Tourist_Assistance", "Page 46", "Page 38", "अध्याय 15: 15.2 पर्यटक सहायता बल स्वीकृत एवं पदस्थापित का विवरण", "Sanctioned and deployed strength of 250 TAF personnel across 19 districts"),
        ("Anti_Tout_Enforcement", "Page 47", "Page 39", "अध्याय 15: 15.4.1 लपकों के विरूद्ध कार्यवाही का विवरण (2022-23 से 2025-26)", "Cases registered against touts/harassers under Rajasthan Tourism Act 2010")
    ]
    ws_ref.append(ref_headers)
    for row in ref_rows:
        ws_ref.append(row)

    # 4. Data Quality Sheet
    ws_dq = wb.create_sheet(title="Data_Quality")
    dq_headers = ["Dataset Affected", "Quality / Reliability Check", "Source Observation", "Verification Status", "Analytical Treatment"]
    dq_rows = [
        ("tourist_arrivals_historical", "Time-series completeness", "Full uninterrupted 55-year series from 1971 to 2025.", "100% Verified against PDF", "Usable directly for long-term compound growth and structural shift analyses."),
        ("tourist_arrivals_monthly", "Reconciliation check", "Sum of 12 months domestic (25,25,03,432) equals annual total exactly.", "100% Verified against PDF", "Perfect internal consistency between Appendix I and Appendix III."),
        ("tourist_arrivals_district", "Geographical coverage", "All 41 districts in Rajasthan covered. District totals reconcile exactly.", "100% Verified against PDF", "Robust basis for spatial and regional tourism concentration analysis."),
        ("foreign_tourist_india_rajasthan", "Provisional indicator", "India FTA for 2025 is provisional through Sept 2025 (61.90 lakh).", "Documented from MoT Snapshot", "Annualized or flagged as provisional in cross-comparison."),
        ("tourism_budget_expenditure", "Financial year cutoff", "FY 2025-26 expenditure reflects 9 months (through December 2025).", "Explicitly flagged in source footnote", "Must not be treated as a full-year spending figure; compared against 9-month pro-rata."),
        ("tourism_schemes_budget", "Token allocations", "Multiple budget heads have token provision of ₹0.01 lakh for accounting heads.", "100% Verified against PDF", "Filtered out of percentage utilization calculations to prevent infinite skew."),
        ("tourist_destinations", "Visitor measurement type", "Visitor numbers are administrative estimates in ranges (e.g., 40-50 Lakh).", "Source clearly states 'अनुमानित संख्या'", "Midpoints used for comparative ranking; treated as estimated footfall, not ticketed counts."),
        ("accommodation_data", "Asset underutilization", "Out of 75 RTDC properties, 38 are closed, 7 leased, and only 30 operated.", "100% Verified against PDF", "Highlighted as key operational bottleneck in accommodation infrastructure analysis."),
        ("tourist_assistance_services", "Cadre composition", "Sanctioned strength expanded from 139 to 250 in 2024-25 across 19 districts.", "100% Verified against PDF", "Examines service density against high-tourist footfall districts.")
    ]
    ws_dq.append(dq_headers)
    for row in dq_rows:
        ws_dq.append(row)

    # 5. Data Sheets
    data_files = [
        ("Tourist_Arrivals_Historical", "output/data/cleaned/tourist_arrivals.csv"),
        ("Tourist_Arrivals_Monthly", "output/data/cleaned/tourist_arrivals_monthly.csv"),
        ("Tourist_Arrivals_District", "output/data/cleaned/tourist_arrivals_district.csv"),
        ("Budget_Expenditure", "output/data/cleaned/tourism_budget_expenditure.csv"),
        ("Scheme_Budget", "output/data/cleaned/tourism_schemes_budget.csv"),
        ("Tourist_Destinations", "output/data/cleaned/tourist_destinations.csv"),
        ("Accommodation_Data", "output/data/cleaned/accommodation_data.csv"),
        ("Accommodation_Units", "output/data/cleaned/accommodation_units_inventory.csv"),
        ("Accommodation_Financials", "output/data/cleaned/accommodation_financials.csv"),
        ("Tourism_Events", "output/data/cleaned/tourism_events.csv"),
        ("Tourist_Assistance", "output/data/cleaned/tourist_assistance_services.csv"),
        ("Tout_Enforcement", "output/data/cleaned/taf_enforcement_cases.csv")
    ]

    for title, fpath in data_files:
        if os.path.exists(fpath):
            df = pd.read_csv(fpath)
            ws = wb.create_sheet(title=title)
            ws.append(list(df.columns))
            for row in df.itertuples(index=False):
                # Clean up NaN for excel
                row_vals = ["" if pd.isna(v) else v for v in row]
                ws.append(row_vals)

    # Formatting all sheets
    for ws in wb.worksheets:
        ws.views.sheetView[0].showGridLines = True
        # Style headers
        if ws.max_row >= 1:
            for col in range(1, ws.max_column + 1):
                cell = ws.cell(row=1, column=col)
                if ws.title != "README":
                    cell.font = header_font
                    cell.fill = header_fill
                    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
                
            # Apply borders and alternating fill
            if ws.title != "README":
                for r in range(2, ws.max_row + 1):
                    for c in range(1, ws.max_column + 1):
                        cell = ws.cell(row=r, column=c)
                        cell.border = box_border
                        if r % 2 == 1:
                            cell.fill = alt_fill
                        # Align numbers right, text left
                        if isinstance(cell.value, (int, float)):
                            cell.alignment = Alignment(horizontal="right", vertical="center")
                        else:
                            cell.alignment = Alignment(horizontal="left", vertical="center")

        # Auto-fit columns
        for col in ws.columns:
            max_len = 0
            col_letter = get_column_letter(col[0].column)
            for cell in col:
                val_str = str(cell.value or "")
                if len(val_str) > max_len:
                    max_len = len(val_str)
            ws.column_dimensions[col_letter].width = min(max(max_len + 3, 12), 50)

    # Specific width for README
    ws_readme.column_dimensions["A"].width = 110

    os.makedirs("output", exist_ok=True)
    wb.save(EXCEL_PATH)
    print(f"Successfully generated Excel workbook: {EXCEL_PATH}")

if __name__ == "__main__":
    create_excel_workbook()
