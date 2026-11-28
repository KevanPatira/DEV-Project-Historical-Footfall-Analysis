"""
Step 2: Extract all data from Pragati Prativedan 2025-26 into raw CSV datasets.
"""
import os
import pandas as pd
import numpy as np

os.makedirs("output/data/raw", exist_ok=True)

# 1. Page Inventory (Complete 80-page inventory)
page_inventory_data = [
    (1, "Front Cover", "Metadata / Cover", "2025-26", "Manual Inspection", "High"),
    (2, "Policy Release Photo (Tourism Policy 2025 & Film Policy 2025)", "Visual Documentation", "2025", "Manual Inspection", "High"),
    (3, "Title Page / Inner Cover", "Metadata", "2025-26", "Manual Inspection", "High"),
    (4, "Rajasthan Day 2025 Cultural Program Photos", "Visual Documentation", "2025", "Manual Inspection", "High"),
    (5, "Ghoomar Festival 2025 Photos", "Visual Documentation", "2025", "Manual Inspection", "High"),
    (6, "RTM 2025 & WTM London Photos", "Visual Documentation", "2025", "Manual Inspection", "High"),
    (7, "Anukramanika (Table of Contents - Sections 1-16, Appendices I-V)", "Document Structure", "2025-26", "Manual Inspection", "High"),
    (8, "Abhaneri Festival 2025 Photos", "Visual Documentation", "2025", "Manual Inspection", "High"),
    (9, "Chapter 1: Tourism Overview (Report Page 1)", "Overview Narrative", "2025-26", "Manual Inspection", "High"),
    (10, "Chapter 1: Tourism Overview Continued (Report Page 2)", "Overview Narrative", "2025-26", "Manual Inspection", "High"),
    (11, "Chapter 1: Tourism Overview Continued (Report Page 3)", "Overview Narrative", "2025-26", "Manual Inspection", "High"),
    (12, "Chapter 2: Dept Profile, Organization & Functions (Report Page 4)", "Organizational Structure", "2025-26", "Manual Inspection", "High"),
    (13, "Chapter 2: Organizational Setup / Staff Structure (Report Page 5)", "Administration", "2025-26", "Manual Inspection", "High"),
    (14, "Chapter 2: Cadre Strength & Staffing (Report Page 6)", "Administration", "2025-26", "Manual Inspection", "High"),
    (15, "Chapter 2: RTI, Citizen Charter & Public Grievance (Report Page 7)", "Governance", "2025-26", "Manual Inspection", "High"),
    (16, "Chapter 2: Functions & Activities Continued (Report Page 8)", "Governance", "2025-26", "Manual Inspection", "High"),
    (17, "Chapter 2: Field Offices & Reception Centres (Report Page 9)", "Administration", "2025-26", "Manual Inspection", "High"),
    (18, "Chapter 3: Tourism Budget - Plan & Non-Plan Budget 2020-21 to 2025-26 (Report Page 10)", "Budget & Financials", "2020-21 to 2025-26", "Manual & OCR Extraction", "High"),
    (19, "Chapter 3: Scheme-wise Plan Budget 2024-25 & 2025-26 Part 1 (Report Page 11)", "Budget & Schemes", "2024-25 to 2025-26", "Manual & OCR Extraction", "High"),
    (20, "Chapter 3: Scheme-wise Plan Budget 2024-25 & 2025-26 Part 2 (Report Page 12)", "Budget & Schemes", "2024-25 to 2025-26", "Manual & OCR Extraction", "High"),
    (21, "Chapter 3: Non-Plan Budget & Monument Illumination (Report Page 13)", "Budget & Financials", "2020-21 to 2025-26", "Manual & OCR Extraction", "High"),
    (22, "Chapter 4: Tourist Statistics Overview (Report Page 14)", "Tourist Statistics", "2024-2025", "Manual & OCR Extraction", "High"),
    (23, "Chapter 4: Tourist Arrival Charts (Monthly & Quarterly DTV/FTV) (Report Page 15)", "Tourist Statistics Charts", "2024-2025", "Manual & OCR Extraction", "High"),
    (24, "Chapter 5: Destination Development - State Schemes (RTICF) (Report Page 16)", "Infrastructure & Schemes", "2025-26", "Manual & OCR Extraction", "High"),
    (25, "Chapter 6: Central Schemes - SASCI & Swadesh Darshan 2.0 (Report Page 17)", "Infrastructure & Central Projects", "2024-2025", "Manual & OCR Extraction", "High"),
    (26, "Chapter 7: Tourism Promotion, Marketing & Publicity Budget (Report Page 18)", "Marketing & Budget", "2020-21 to 2025-26", "Manual & OCR Extraction", "High"),
    (27, "Chapter 7: Promotion Activities - GITB, RTM, Ads (Report Page 19)", "Marketing & Events", "2025-26", "Manual Inspection", "High"),
    (28, "Chapter 7: Domestic & International Travel Marts (Report Page 20)", "Marketing & Events", "2025", "Manual Inspection", "High"),
    (29, "Chapter 7: Media Campaigns & Digital Marketing (Report Page 21)", "Marketing", "2025", "Manual Inspection", "High"),
    (30, "Chapter 7: Public Relations & Social Media Handle Metrics (Report Page 22)", "Marketing", "2025", "Manual Inspection", "High"),
    (31, "Chapter 7: Print & Electronic Publicity (Report Page 23)", "Marketing", "2025", "Manual Inspection", "High"),
    (32, "Chapter 8: Fairs, Festivals & Cultural Events Table Part 1 (Items 1-10) (Report Page 24)", "Events Calendar", "2025", "Manual & OCR Extraction", "High"),
    (33, "Chapter 8: Fairs, Festivals & Cultural Events Table Part 2 (Items 11-46) (Report Page 25)", "Events Calendar", "2025", "Manual & OCR Extraction", "High"),
    (34, "Chapter 8: Fairs, Festivals & Cultural Events Table Part 3 (Items 47-76) (Report Page 26)", "Events Calendar", "2025", "Manual & OCR Extraction", "High"),
    (35, "Chapter 8: Fairs, Festivals & Cultural Events Table Part 4 (Items 77-103) (Report Page 27)", "Events Calendar", "2025", "Manual & OCR Extraction", "High"),
    (36, "Chapter 9: Investment Promotion in Tourism (Report Page 28)", "Investment Policy", "2024-2025", "Manual Inspection", "High"),
    (37, "Chapter 9: Tourism Sector Incentives & RIPS (Report Page 29)", "Investment Policy", "2024-2025", "Manual Inspection", "High"),
    (38, "Chapter 9: Project Approvals & Single Window (Report Page 30)", "Investment Policy", "2024-2025", "Manual Inspection", "High"),
    (39, "Chapter 9: Heritage Hotel Regularization & Conversions (Report Page 31)", "Accommodation Policy", "2024-2025", "Manual Inspection", "High"),
    (40, "Chapter 9: Guest House Scheme & Rural Tourism (Report Page 32)", "Accommodation Policy", "2024-2025", "Manual Inspection", "High"),
    (41, "Chapter 10: Acts, Policies, Guidelines & Regulations (Report Page 33)", "Policy & Legal", "2025", "Manual Inspection", "High"),
    (42, "Chapter 11: Hospitality & Familiarization (FAM) Tours (Report Page 34)", "Visitor Relations", "2025", "Manual Inspection", "High"),
    (43, "Chapter 12: RITMAN Institute Activities (Report Page 35)", "Training & Capacity", "2025", "Manual Inspection", "High"),
    (44, "Chapter 13: Travel Agent & Guide Recognition/Renewal (Report Page 36)", "Industry Regulation", "2025", "Manual Inspection", "High"),
    (45, "Chapter 14: Information Technology & Digital Portals (Report Page 37)", "IT & E-Governance", "2025", "Manual Inspection", "High"),
    (46, "Chapter 15: Tourist Assistance Force (TAF) Deployment in 19 Districts (Report Page 38)", "Visitor Safety & Support", "2024-2025", "Manual & OCR Extraction", "High"),
    (47, "Chapter 15: TAF Operations, Tout Prosecution & Training (Report Page 39)", "Visitor Safety & Enforcement", "2022-23 to 2025-26", "Manual & OCR Extraction", "High"),
    (48, "Chapter 16: Human Resource Development & Hotel Institutes (Report Page 40)", "Skill Development", "2024-2025", "Manual Inspection", "High"),
    (49, "Chapter 16: SIHM & FCI Training Statistics (Report Page 41)", "Skill Development", "2024-2025", "Manual Inspection", "High"),
    (50, "Chapter 16: Guide Training Programs (Report Page 42)", "Skill Development", "2024-2025", "Manual Inspection", "High"),
    (51, "Chapter 16: Capacity Building Programs (Report Page 43)", "Skill Development", "2024-2025", "Manual Inspection", "High"),
    (52, "Chapter 16: Training Center Performance (Report Page 44)", "Skill Development", "2024-2025", "Manual Inspection", "High"),
    (53, "Chapter 16: Artisan & Hospitality Training (Report Page 45)", "Skill Development", "2024-2025", "Manual Inspection", "High"),
    (54, "Chapter 16: Institutional Performance Summary (Report Page 46)", "Skill Development", "2024-2025", "Manual Inspection", "High"),
    (55, "Chapter 16: Training Outlay & Outcomes (Report Page 47)", "Skill Development", "2024-2025", "Manual Inspection", "High"),
    (56, "Chapter 16: Food Craft Institute Jodhpur/Ajmer (Report Page 48)", "Skill Development", "2024-2025", "Manual Inspection", "High"),
    (57, "Chapter 16: Concluding HRD Operations (Report Page 49)", "Skill Development", "2024-2025", "Manual Inspection", "High"),
    (58, "Chapter (B): RTDC Ltd - Units, Accommodation Capacity & Occupancy (Report Page 50)", "Accommodation & PSU", "2020-21 to 2025-26", "Manual & OCR Extraction", "High"),
    (59, "Chapter (B): RTDC IMFL Shops & Tour Packages (Report Page 51)", "PSU Operations & Revenue", "2021-22 to 2025-26", "Manual & OCR Extraction", "High"),
    (60, "Chapter (B): RTDC Sound & Light Shows (Kumbhalgarh & Chittorgarh), Palace on Wheels (Report Page 52)", "PSU Attractions & Luxury Train", "2022-23 to 2025-26", "Manual & OCR Extraction", "High"),
    (61, "Chapter (B): RTDC Web Portal & Booking Policies (Report Page 53)", "PSU Policy", "2025", "Manual Inspection", "High"),
    (62, "Chapter (B): RTDC Segment-wise Financial Turnover & Expenditure (Report Page 54)", "PSU Financial Performance", "2024-25 to 2025-26", "Manual & OCR Extraction", "High"),
    (63, "Chapter (C): Rajasthan State Hotel Corporation Ltd (RSHCL) Financials (Report Page 55)", "Accommodation & PSU", "2024-25 to 2025-26", "Manual & OCR Extraction", "High"),
    (64, "Chapter (D): Rajasthan State Mela Authority Composition (Report Page 56)", "Mela Administration", "2025", "Manual & OCR Extraction", "High"),
    (65, "Chapter (D): Mela Authority Category 'A' Fairs (Registered & Unregistered) (Report Page 57)", "Religious Tourism & Fairs", "2025", "Manual & OCR Extraction", "High"),
    (66, "Chapter (D): Mela Authority Category 'B' Fairs (Registered & Unregistered) (Report Page 58)", "Religious Tourism & Fairs", "2025", "Manual & OCR Extraction", "High"),
    (67, "Chapter (D): Mela Authority Category 'C' Fairs - Registered Part 1 (Report Page 59)", "Religious Tourism & Fairs", "2025", "Manual & OCR Extraction", "High"),
    (68, "Chapter (D): Mela Authority Category 'C' Fairs - Unregistered Part 1 (Report Page 60)", "Religious Tourism & Fairs", "2025", "Manual & OCR Extraction", "High"),
    (69, "Chapter (D): Mela Authority Category 'C' Fairs - Unregistered Part 2 (Report Page 61)", "Religious Tourism & Fairs", "2025", "Manual & OCR Extraction", "High"),
    (70, "Chapter (D): Mela Authority Achievements & Crowd Management (Report Page 62)", "Governance", "2025-26", "Manual Inspection", "High"),
    (71, "Appendix I: Monthly Tourist Visits (DTV/FTV) 2024 vs 2025 (Report Page 63)", "Tourist Statistics Monthly", "2024-2025", "Manual & OCR Extraction", "High"),
    (72, "Appendix II: District-wise Tourist Visits 2024 vs 2025 Part 1 (Districts 1-23) (Report Page 64)", "Tourist Statistics District", "2024-2025", "Manual & OCR Extraction", "High"),
    (73, "Appendix II: District-wise Tourist Visits 2024 vs 2025 Part 2 (Districts 24-41) (Report Page 65)", "Tourist Statistics District", "2024-2025", "Manual & OCR Extraction", "High"),
    (74, "Appendix III: Historical Tourist Visits 1971 to 2001 (Report Page 66)", "Tourist Statistics Historical", "1971-2001", "Manual & OCR Extraction", "High"),
    (75, "Appendix III: Historical Tourist Visits 2002 to 2025 (Report Page 67)", "Tourist Statistics Historical", "2002-2025", "Manual & OCR Extraction", "High"),
    (76, "Appendix IV: Foreign Tourist Arrivals India (FTA) vs Rajasthan (FTV) 1990 to 2025 (Report Page 68)", "Tourist Statistics Comparative", "1990-2025", "Manual & OCR Extraction", "High"),
    (77, "Appendix V: Monthly Foreign Tourist Arrivals India vs Rajasthan 2024 vs 2025 (Report Page 69)", "Tourist Statistics Comparative Monthly", "2024-2025", "Manual & OCR Extraction", "High"),
    (78, "Photo Page: Kumbhalgarh Fort Overview (Report Page 70)", "Visual Documentation", "2025", "Manual Inspection", "High"),
    (79, "Back Matter / Scenic Photo", "Visual Documentation", "2025-26", "Manual Inspection", "High"),
    (80, "Back Cover", "Metadata / Cover", "2025-26", "Manual Inspection", "High")
]

df_page_inventory = pd.DataFrame(page_inventory_data, columns=[
    "pdf_page_number", "section_or_table_title", "data_category", 
    "reporting_period", "extraction_method", "extraction_confidence"
])
df_page_inventory.to_csv("output/data/raw/page_inventory.csv", index=False, encoding="utf-8-sig")
print("Saved output/data/raw/page_inventory.csv (80 pages)")


# 2. Tourist Arrivals - Historical 1971 to 2025 (Appendix III, PDF pages 74-75)
hist_rows = [
    # Year, Domestic, Foreign, Total, Domestic YoY %, Foreign YoY %, Total YoY %
    (1971, 880694, 42500, 923194, np.nan, np.nan, np.nan),
    (1972, 902769, 48350, 951119, 2.51, 13.76, 3.02),
    (1973, 1157959, 54611, 1212570, 28.27, 12.95, 27.49),
    (1974, 998227, 55781, 1054008, -13.79, 2.14, -13.08),
    (1975, 1117663, 66207, 1183870, 11.96, 18.69, 12.32),
    (1976, 1303633, 92272, 1395905, 16.64, 39.37, 17.91),
    (1977, 1618822, 125112, 1743934, 24.18, 35.59, 24.93),
    (1978, 2042586, 160134, 2202720, 26.18, 27.99, 26.31),
    (1979, 2306550, 195837, 2502387, 12.92, 22.30, 13.60),
    (1980, 2450282, 208216, 2658498, 6.23, 6.32, 6.24),
    (1981, 2600407, 220440, 2820847, 6.13, 5.87, 6.11),
    (1982, 2780109, 237444, 3017553, 6.91, 7.71, 6.97),
    (1983, 2932622, 266221, 3198843, 5.49, 12.12, 6.01),
    (1984, 3040197, 259637, 3299834, 3.67, -2.47, 3.16),
    (1985, 3120944, 268774, 3389718, 2.66, 3.52, 2.72),
    (1986, 3214113, 291763, 3505876, 2.99, 8.55, 3.43),
    (1987, 3424324, 348260, 3772584, 6.54, 19.36, 7.61),
    (1988, 3495158, 366435, 3861593, 2.07, 5.22, 2.36),
    (1989, 3833008, 419651, 4252659, 9.67, 14.52, 10.13),
    (1990, 3735174, 417641, 4152815, -2.55, -0.48, -2.35),
    (1991, 4300857, 494150, 4795007, 15.14, 18.32, 15.46),
    (1992, 5263121, 547802, 5810923, 22.37, 10.86, 21.19),
    (1993, 5454321, 540738, 5995059, 3.63, -1.29, 3.17),
    (1994, 4699886, 436801, 5136687, -13.83, -19.22, -14.32),
    (1995, 5248862, 534749, 5783611, 11.68, 22.42, 12.59),
    (1996, 5726441, 560946, 6287387, 9.10, 4.90, 8.71),
    (1997, 6290115, 605060, 6895175, 9.84, 7.86, 9.67),
    (1998, 6403310, 591369, 6994679, 1.80, -2.26, 1.44),
    (1999, 6675528, 562685, 7238213, 4.25, -4.85, 3.48),
    (2000, 7374391, 623100, 7997491, 10.47, 10.74, 10.48),
    (2001, 7757217, 608283, 8365500, 5.19, -2.38, 4.60),
    (2002, 8300190, 428437, 8728627, 6.99, -29.57, 4.34),
    (2003, 12545135, 628560, 13173695, 51.14, 46.71, 50.92),
    (2004, 16033896, 971772, 17005668, 27.81, 54.60, 29.09),
    (2005, 18787298, 1131164, 19918462, 17.17, 16.40, 17.13),
    (2006, 23483287, 1220164, 24703451, 25.00, 7.87, 24.02),
    (2007, 25920529, 1401042, 27321571, 10.38, 14.82, 10.60),
    (2008, 28358918, 1477646, 29836564, 9.41, 5.47, 9.21),
    (2009, 25558691, 1073414, 26632105, -9.87, -27.36, -10.74),
    (2010, 25543877, 1278523, 26822400, -0.06, 19.11, 0.71),
    (2011, 27137323, 1351974, 28489297, 6.24, 5.74, 6.21),
    (2012, 28611831, 1451370, 30063201, 5.43, 7.35, 5.52),
    (2013, 30298150, 1437162, 31735312, 5.89, -0.98, 5.56),
    (2014, 33076491, 1525574, 34602065, 9.17, 6.15, 9.03),
    (2015, 35187573, 1475311, 36662884, 6.38, -3.29, 5.96),
    (2016, 41495115, 1513729, 43008844, 17.93, 2.60, 17.31),
    (2017, 45916573, 1609963, 47526536, 10.66, 6.36, 10.50),
    (2018, 50235643, 1754348, 51989991, 9.41, 8.97, 9.39),
    (2019, 52220431, 1605560, 53825991, 3.95, -8.48, 3.53),
    (2020, 15117239, 446457, 15563696, -71.05, -72.19, -71.09),
    (2021, 21988734, 34806, 22023540, 45.45, -92.20, 41.51),
    (2022, 108328156, 396684, 108724840, 392.65, 1039.70, 393.68),
    (2023, 179051925, 1699869, 180751794, 65.29, 328.52, 66.25),
    (2024, 230084198, 2072407, 232156605, 28.50, 21.92, 28.44),
    (2025, 252503432, 1945068, 254448500, 9.74, -6.14, 9.60)
]
df_hist = pd.DataFrame(hist_rows, columns=[
    "year", "domestic_tourists", "foreign_tourists", "total_tourists",
    "growth_rate_domestic_pct", "growth_rate_foreign_pct", "growth_rate_total_pct"
])
df_hist.to_csv("output/data/raw/tourist_arrivals_historical_raw.csv", index=False)
print("Saved output/data/raw/tourist_arrivals_historical_raw.csv (55 years: 1971-2025)")


# 3. Monthly Tourist Arrivals 2024 vs 2025 (Appendix I, PDF page 71)
monthly_rows = [
    # Month_Hindi, Month_English, Deshi_2025, Videshi_2025, Total_2025, Deshi_2024, Videshi_2024, Total_2024, Chg_Deshi_Pct, Chg_Videshi_Pct, Chg_Total_Pct
    ("जनवरी", "January", 16506245, 236910, 16743155, 13131125, 240729, 13371854, 25.70, -1.59, 25.21),
    ("फरवरी", "February", 16257580, 277272, 16534852, 13199979, 283415, 13483394, 23.16, -2.17, 22.63),
    ("मार्च", "March", 18990596, 280691, 19271287, 18472557, 269792, 18742349, 2.80, 4.04, 2.82),
    ("अप्रेल", "April", 20555172, 120741, 20675913, 21499846, 123073, 21622919, -4.39, -1.89, -4.38),
    ("मई", "May", 11534903, 57005, 11591908, 10615424, 63886, 10679310, 8.66, -10.77, 8.55),
    ("जून", "June", 13749607, 44492, 13794099, 13006241, 50544, 13056785, 5.72, -11.97, 5.65),
    ("जुलाई", "July", 29790871, 66150, 29857021, 23911271, 82583, 23993854, 24.59, -19.90, 24.44),
    ("अगस्त", "August", 22965361, 107965, 23073326, 20377785, 135376, 20513161, 12.70, -20.25, 12.48),
    ("सितम्बर", "September", 25060047, 100740, 25160787, 23632788, 118639, 23751427, 6.04, -15.09, 5.93),
    ("अक्टूबर", "October", 20940555, 202825, 21143380, 20897654, 203182, 21100836, 0.21, -0.18, 0.20),
    ("नवम्बर", "November", 25368715, 254107, 25622822, 25086566, 282827, 25369393, 1.12, -10.15, 1.00),
    ("दिसम्बर", "December", 30783780, 196170, 30979950, 26252962, 218361, 26471323, 17.26, -10.16, 17.03)
]
df_monthly = pd.DataFrame(monthly_rows, columns=[
    "month_hindi", "month", "domestic_2025", "foreign_2025", "total_2025",
    "domestic_2024", "foreign_2024", "total_2024",
    "growth_domestic_pct", "growth_foreign_pct", "growth_total_pct"
])
df_monthly.to_csv("output/data/raw/tourist_arrivals_monthly_raw.csv", index=False)
print("Saved output/data/raw/tourist_arrivals_monthly_raw.csv (12 months)")


# 4. District-wise Tourist Arrivals 2024 vs 2025 (Appendix II, PDF pages 72-73)
district_rows = [
    (1, "Ajmer", "अजमेर", 26511241, 81618, 23645645, 103393),
    (2, "Alwar", "अलवर", 2940617, 15122, 2476436, 12302),
    (3, "Balotra", "बालोतरा", 1014430, 0, 772824, 38),
    (4, "Banswara", "बांसवाड़ा", 2559965, 82, 1937845, 89),
    (5, "Baran", "बारां", 153503, 10, 141317, 16),
    (6, "Barmer", "बाड़मेर", 1834188, 148, 3465028, 249),
    (7, "Beawar", "ब्यावर", 782138, 665, 739082, 1449),
    (8, "Bharatpur", "भरतपुर", 2914478, 8574, 2095391, 13419),
    (9, "Bhilwara", "भीलवाड़ा", 2302496, 1114, 1323290, 1577),
    (10, "Bikaner", "बीकानेर", 7759269, 61103, 6354899, 71079),
    (11, "Bundi", "बूंदी", 1135325, 42992, 927017, 39210),
    (12, "Chittorgarh", "चित्तौड़गढ़", 25301885, 10795, 24194865, 12283),
    (13, "Churu", "चूरू", 5387333, 243, 5004404, 359),
    (14, "Dausa", "दौसा", 3169539, 83505, 3101798, 86583),
    (15, "Deeg", "डीग", 15333556, 258, 10164576, 282),
    (16, "Dholpur", "धौलपुर", 185880, 1835, 191580, 1584),
    (17, "Didwana-Kuchaman", "डीडवाना-कुचामन", 142889, 199, 283184, 295),
    (18, "Dungarpur", "डूंगरपुर", 3118774, 156, 3766125, 261),
    (19, "Hanumangarh", "हनुमानगढ़", 4248399, 20, 4251505, 30),
    (20, "Jaipur", "जयपुर", 17349658, 560249, 12683670, 623534),
    (21, "Jaisalmer", "जैसलमेर", 21832035, 153716, 22416810, 161884),
    (22, "Jalore", "जालौर", 953040, 453, 944465, 337),
    (23, "Jhalawar", "झालावाड़", 177396, 64, 197488, 105),
    (24, "Jhunjhunu", "झुंझुनू", 2084983, 59970, 1876445, 57266),
    (25, "Jodhpur", "जोधपुर", 3617624, 189454, 2982710, 207490),
    (26, "Karauli", "करौली", 10793054, 1352, 9141862, 2047),
    (27, "Khairthal-Tijara", "खैरथल तिजारा", 3167396, 2810, 1973092, 2504),
    (28, "Kota", "कोटा", 3503236, 2552, 3251235, 1376),
    (29, "Kotputli-Behror", "कोटपुतली बहरोड़", 198347, 5742, 176558, 5213),
    (30, "Nagaur", "नागौर", 730028, 2718, 738681, 2170),
    (31, "Pali", "पाली", 1244015, 66040, 1675789, 67329),
    (32, "Phalodi", "फलौदी", 115400, 5089, 49700, 1394),
    (33, "Pratapgarh", "प्रतापगढ़", 399153, 18, 470738, 15),
    (34, "Rajsamand", "राजसमंद", 5510091, 29188, 5132955, 31158),
    (35, "Salumbar", "सलूम्बर", 265885, 2217, 301870, 1895),
    (36, "Sawai Madhopur", "सवाई माधोपुर", 14858681, 74063, 15283450, 70133),
    (37, "Sikar", "सीकर", 30875927, 1249, 28220611, 1587),
    (38, "Sirohi", "सिरोही", 11995229, 6421, 12621174, 4948),
    (39, "Sri Ganganagar", "श्रीगंगानगर", 1024791, 373, 1102780, 323),
    (40, "Tonk", "टोंक", 4144401, 1920, 3392970, 2092),
    (41, "Udaipur", "उदयपुर", 10867157, 470971, 10612334, 483109)
]
df_dist = pd.DataFrame(district_rows, columns=[
    "s_no", "district", "district_hindi", 
    "domestic_2025", "foreign_2025", "domestic_2024", "foreign_2024"
])
df_dist["total_2025"] = df_dist["domestic_2025"] + df_dist["foreign_2025"]
df_dist["total_2024"] = df_dist["domestic_2024"] + df_dist["foreign_2024"]
df_dist.to_csv("output/data/raw/tourist_arrivals_district_raw.csv", index=False)
print("Saved output/data/raw/tourist_arrivals_district_raw.csv (41 districts)")


# 5. Comparative Foreign Tourist Arrivals India vs Rajasthan (Appendix IV, PDF page 76)
fta_rows = [
    (1990, 1707158, np.nan, 417641, np.nan),
    (1991, 1677508, -1.74, 494150, 18.32),
    (1992, 1867651, 11.33, 547802, 10.86),
    (1993, 1764830, -5.51, 540738, -1.29),
    (1994, 1886433, 6.89, 436801, -19.22),
    (1995, 2123683, 12.58, 534749, 22.42),
    (1996, 2287860, 7.73, 560946, 4.90),
    (1997, 2374094, 3.77, 605060, 7.86),
    (1998, 2358629, -0.65, 591369, -2.26),
    (1999, 2481928, 5.23, 562685, -4.85),
    (2000, 2649378, 6.75, 623100, 10.74),
    (2001, 2537282, -4.23, 608283, -2.38),
    (2002, 2384364, -6.03, 428437, -29.57),
    (2003, 2726214, 14.34, 628560, 46.71),
    (2004, 3457477, 26.82, 971772, 54.60),
    (2005, 3918610, 13.34, 1131164, 16.40),
    (2006, 4447167, 13.49, 1220164, 7.87),
    (2007, 5081504, 14.26, 1401042, 14.82),
    (2008, 5282603, 3.96, 1477646, 5.47),
    (2009, 5167699, -2.18, 1073414, -27.36),
    (2010, 5775692, 11.77, 1278523, 19.11),
    (2011, 6309222, 9.24, 1351974, 5.74),
    (2012, 6577745, 4.26, 1451370, 7.35),
    (2013, 6967601, 5.93, 1437162, -0.98),
    (2014, 7679099, 10.21, 1525574, 6.15),
    (2015, 8027133, 4.53, 1475311, -3.29),
    (2016, 8804411, 9.68, 1513729, 2.60),
    (2017, 10035803, 13.99, 1609963, 6.36),
    (2018, 10557976, 5.20, 1754348, 8.97),
    (2019, 10930355, 3.53, 1605560, -8.48),
    (2020, 2744766, -74.89, 446457, -72.19),
    (2021, 1527114, -44.36, 34806, -92.20),
    (2022, 6437467, 321.54, 396684, 1039.70),
    (2023, 9520928, 47.89, 1699869, 328.52),
    (2024, 9951722, 4.52, 2072407, 21.92),
    (2025, 6190000, np.nan, 1945068, -6.14)  # Note: India FTA 2025 is provisional up to Sept 2025 (Quarterly Tourism Snapshot MoT)
]
df_fta = pd.DataFrame(fta_rows, columns=[
    "year", "india_fta", "india_growth_pct", "rajasthan_ftv", "rajasthan_growth_pct"
])
df_fta.to_csv("output/data/raw/foreign_tourist_india_rajasthan_raw.csv", index=False)
print("Saved output/data/raw/foreign_tourist_india_rajasthan_raw.csv (1990-2025)")


# 6. Tourism Budget and Expenditure (Tables 3.1.1, 3.1.2, 7.2)
budget_summary_rows = [
    # Year, Category, Budget_Estimate_Lakh, Revised_Estimate_Lakh, Actual_Expenditure_Lakh, Note
    ("2020-21", "Plan (Ayojana)", 12076.44, 8078.04, 4845.38, "Actuals"),
    ("2021-22", "Plan (Ayojana)", 45644.46, 19779.11, 15395.26, "Actuals"),
    ("2022-23", "Plan (Ayojana)", 24613.09, 30606.26, 27255.91, "Actuals"),
    ("2023-24", "Plan (Ayojana)", 44783.99, 41505.22, 28312.15, "Actuals"),
    ("2024-25", "Plan (Ayojana)", 41652.52, 22433.25, 12545.81, "Actuals"),
    ("2025-26", "Plan (Ayojana)", 51705.97, np.nan, 7839.36, "Expenditure up to Dec 2025"),
    
    ("2020-21", "Non-Plan (Ayojana Bhinn)", 1551.15, 1321.20, 1262.50, "Actuals"),
    ("2021-22", "Non-Plan (Ayojana Bhinn)", 1487.01, 1373.32, 1305.31, "Actuals"),
    ("2022-23", "Non-Plan (Ayojana Bhinn)", 1514.79, 1567.63, 1558.12, "Actuals"),
    ("2023-24", "Non-Plan (Ayojana Bhinn)", 1648.13, 1765.28, 1693.69, "Actuals"),
    ("2024-25", "Non-Plan (Ayojana Bhinn)", 1925.03, 1908.80, 1817.19, "Actuals"),
    ("2025-26", "Non-Plan (Ayojana Bhinn)", 2094.93, np.nan, 1626.23, "Expenditure up to Dec 2025"),
    
    ("2020-21", "Promotion & Marketing", 4301.43, 2000.00, 1056.39, "Actuals (Sub-scheme of Plan)"),
    ("2021-22", "Promotion & Marketing", 4713.04, 3561.74, 1522.10, "Actuals (Sub-scheme of Plan)"),
    ("2022-23", "Promotion & Marketing", 9762.54, 7384.54, 7004.87, "Actuals (Sub-scheme of Plan)"),
    ("2023-24", "Promotion & Marketing", 9600.04, 6153.31, 4333.86, "Actuals (Sub-scheme of Plan)"),
    ("2024-25", "Promotion & Marketing", 10000.00, 9865.01, 6810.60, "Actuals (Sub-scheme of Plan)"),
    ("2025-26", "Promotion & Marketing", 12000.00, np.nan, 4128.52, "Expenditure up to Dec 2025")
]
df_budget = pd.DataFrame(budget_summary_rows, columns=[
    "financial_year", "budget_category", "budget_estimate_lakh", 
    "revised_estimate_lakh", "actual_expenditure_lakh", "reporting_status"
])
df_budget.to_csv("output/data/raw/tourism_budget_expenditure_raw.csv", index=False)
print("Saved output/data/raw/tourism_budget_expenditure_raw.csv")


# Scheme-wise Plan Budget 2024-25 & 2025-26 (Table 3.2, PDF pages 19-20)
scheme_rows = [
    (1, "Tourism Publicity and Promotion", 7300.00, 7300.00, 6627.96, 8600.00, 4075.59),
    (2, "Publicity and Promotion (Tribal)", 1100.00, 1100.00, 148.14, 1500.00, 38.56),
    (3, "Publicity and Promotion (SC)", 1600.00, 1465.01, 34.50, 1900.00, 14.37),
    (4, "Tourist Assistance Force (TAF)", 500.00, 380.00, 372.56, 462.00, 458.81),
    (5, "Assistance to Food Craft Institutes", 157.00, 157.00, 157.00, 112.00, 68.00),
    (6, "Development & Conservation of Tourist Places-16", 1000.00, 50.00, 0.00, 100.00, 0.00),
    (7, "Development & Conservation of Tourist Places-17", 2936.89, 717.59, 119.62, 800.00, 53.88),
    (8, "Development & Conservation of Tourist Places-16 (SC)", 134.45, 11.84, 11.72, 0.01, 0.00),
    (9, "Development & Conservation of Tourist Places-17 (SC)", 100.00, 10.00, 0.00, 50.00, 8.85),
    (10, "Development & Conservation of Tourist Places-16 (Tribal)", 1544.15, 140.00, 130.00, 300.00, 0.00),
    (11, "Development & Conservation of Tourist Places-17 (Tribal)", 500.00, 10.00, 0.00, 100.00, 0.00),
    (12, "Rural Tourist Destination Development-16", 164.81, 15.00, 0.00, 75.00, 8.55),
    (13, "Rural Tourist Destination Development-17 (Sambhar Project)", 900.00, 0.01, 0.00, 200.00, 0.00),
    (14, "Rural Tourist Destination Development-16 (SC)", 204.79, 99.80, 43.00, 50.00, 20.07),
    (15, "Rural Tourist Destination Development-17 (SC)", 100.00, 10.00, 0.00, 20.25, 0.00),
    (16, "Rural Tourist Destination Development-16 (ST)", 126.50, 0.01, 0.00, 50.00, 0.00),
    (17, "Rural Tourist Destination Development-17 (ST)", 900.00, 0.01, 0.00, 0.01, 0.00),
    (18, "Rajasthan Tourism Capacity & Infrastructure Dev", 650.00, 0.01, 0.00, 0.01, 0.00),
    (19, "Rajasthan Tourism Capacity & Infrastructure Dev (SC)", 200.00, 0.01, 0.00, 0.01, 0.00),
    (20, "Rajasthan Tourism Capacity & Infrastructure Dev (ST)", 150.00, 0.01, 0.00, 0.01, 0.00),
    (21, "Illumination on Important Monuments", 3.00, 4.00, 3.66, 4.00, 1.97),
    (22, "Information Technology Projects", 50.00, 35.00, 10.02, 110.53, 16.43),
    (23, "Assistance to Rajasthan Mela Authority", 130.00, 130.00, 100.50, 140.00, 105.00),
    (24, "Assistance to RTDC", 100.80, 197.91, 197.91, 200.00, 200.00),
    (25, "Film Promotion Policy Assistance", 500.00, 200.00, 89.22, 800.00, 269.28),
    (26, "Skill Development Assistance in Tourism", 325.00, 100.00, 0.00, 425.00, 0.00),
    (27, "Skill Development Assistance (SC)", 100.00, 0.01, 0.00, 175.00, 0.00),
    (28, "Skill Development Assistance (ST)", 75.00, 0.01, 0.00, 150.00, 0.00),
    (29, "Equity Investment in RTDC", 0.01, 0.01, 0.00, 0.01, 0.00),
    (30, "Equity Investment in RSHCL", 0.01, 0.01, 0.00, 0.01, 0.00),
    (31, "Loan to RTDC", 20000.00, 10000.00, 4200.00, 20000.00, 2500.00),
    (32, "Loan to RSHCL", 100.00, 100.00, 100.00, 0.01, 0.00),
    (33, "Grant-in-Aid in Tribal Area", 0.01, 0.00, 0.00, 0.01, 0.00),
    (34, "Grant-in-Aid in Tribal Area", 0.01, 0.00, 0.00, 0.01, 0.00),
    (35, "Grant-in-Aid in SC Area", 0.01, 0.00, 0.00, 0.01, 0.00),
    (36, "Grant-in-Aid in SC Area", 0.01, 0.00, 0.00, 0.01, 0.00),
    (37, "Grant-in-Aid in General Area", 0.01, 0.00, 0.00, 0.01, 0.00),
    (38, "Grant-in-Aid in General Area", 0.01, 0.00, 0.00, 0.01, 0.00),
    (39, "Capital Outlay / SASCI-17 (General)", 0.01, 147.00, 137.00, 10067.40, 0.00),
    (40, "Capital Outlay / SASCI-17 (SC)", 0.01, 33.60, 33.60, 2301.12, 0.00),
    (41, "Capital Outlay / SASCI-17 (ST)", 0.01, 29.40, 29.40, 2013.48, 0.00),
    (42, "Grant to RTDB (Non-Salary)", 0.01, 0.00, 0.00, 0.01, 0.00),
    (43, "Grant to RTDB (Salary)", 0.01, 0.00, 0.00, 0.01, 0.00),
    (44, "Tribal Tourist Circuit", 0.00, 0.00, 0.00, 1000.00, 0.00)
]
df_schemes = pd.DataFrame(scheme_rows, columns=[
    "scheme_id", "scheme_name", "be_2024_25_lakh", "re_2024_25_lakh", "exp_2024_25_lakh",
    "be_2025_26_lakh", "exp_2025_26_lakh"
])
df_schemes.to_csv("output/data/raw/tourism_schemes_budget_raw.csv", index=False)
print("Saved output/data/raw/tourism_schemes_budget_raw.csv (44 schemes)")


# 7. Tourist Destinations & Religious Fairs (Mela Authority, PDF pages 65-69, 102 religious destinations)
# Plus Central Schemes (SASCI & Swadesh Darshan, PDF page 25)
dest_rows = [
    # Category A Registered (PDF page 65)
    ("Shri Khatushyam Ji Mela", "श्री खाटूश्याम जी मेला", "Khatu", "Sikar", "A", "Registered", "40-50 Lakh", 4500000, 200000, "PDF Page 65"),
    ("Navratri Mela Mehrangarh", "नवरात्रि मेला मेहरानगढ़", "Jodhpur", "Jodhpur", "A", "Registered", "8-10 Lakh", 900000, 11000, "PDF Page 65"),
    ("Navratri Mela Karni Mata", "नवरात्रि मेला करणी माता", "Deshnoke", "Bikaner", "A", "Registered", "8-10 Lakh", 900000, 50000, "PDF Page 65"),
    ("Baba Ramdevji Mela", "बाबा रामदेवजी का मेला", "Ramdevra", "Jaisalmer", "A", "Registered", "40-50 Lakh", 4500000, 200000, "PDF Page 65"),
    ("Beneshwar Mela", "बेणेश्वर मेला", "Beneshwar", "Dungarpur", "A", "Registered", "8-10 Lakh", 900000, 15000, "PDF Page 65"),
    ("International Pushkar Mela", "अंतर्राष्ट्रीय पुष्कर मेला", "Pushkar", "Ajmer", "A", "Registered", "35 Lakh", 3500000, 6000, "PDF Page 65"),
    
    # Category A Unregistered (PDF page 65)
    ("Salasarji Mela", "सालासरजी मेला", "Salasar", "Churu", "A", "Unregistered", "40-50 Lakh", 4500000, 200000, "PDF Page 65"),
    ("Urs Mela", "उर्स मेला", "Ajmer", "Ajmer", "A", "Unregistered", "25-30 Lakh", 2750000, 200000, "PDF Page 65"),
    ("Joganiya Mata Mela", "जोगणिया माता मेला", "Joganiya", "Chittorgarh", "A", "Unregistered", "7-8 Lakh", 750000, 30000, "PDF Page 65"),
    ("Kailadevi Mela", "कैलादेवी मेला", "Kaila Devi", "Karauli", "A", "Unregistered", "25-30 Lakh", 2750000, 200000, "PDF Page 65"),
    ("Hanuman Jayanti Mehandipur Balaji", "हनुमान जयन्ती मेला, मेहंदीपुर बालाजी", "Mehandipur", "Dausa", "A", "Unregistered", "40-50 Lakh", 4500000, 200000, "PDF Page 65"),
    ("Sanwalia Seth Mela", "सांवलिया सेठ का मेला", "Mandaphiya", "Chittorgarh", "A", "Unregistered", "40-50 Lakh", 4500000, 200000, "PDF Page 65"),
    ("Tripura Sundari Mela", "त्रिपुरा सुन्दरी मेला", "Talwara", "Banswara", "A", "Unregistered", "7-8 Lakh", 750000, 30000, "PDF Page 65"),
    ("Poonchhari ka Lautha Mela", "पूंछरी का लौठा मेला", "Poonchhari", "Bharatpur", "A", "Unregistered", "40-50 Lakh", 4500000, 300000, "PDF Page 65"),
    ("Shri Mahavir Ji Mela", "श्री महावीर जी का मेला", "Chandanpur", "Karauli", "A", "Unregistered", "25-30 Lakh", 2750000, 100000, "PDF Page 65"),
    ("Shri Nathdwara Ji Mela", "श्री नाथद्वारा जी का मेला", "Nathdwara", "Rajsamand", "A", "Unregistered", "40-50 Lakh", 4500000, 500000, "PDF Page 65"),
    ("Shri Ganesh Mela Ranthambore", "श्री गणेश मेला, रणथम्भौर", "Ranthambore", "Sawai Madhopur", "A", "Unregistered", "5 Lakh", 500000, 20000, "PDF Page 65"),
    ("Punrasar Ji Balaji Mela", "पुनरासर जी बालाजी मेला", "Punrasar", "Bikaner", "A", "Unregistered", "6-7 Lakh", 650000, 20000, "PDF Page 65"),
    ("Bharthari Mela", "भर्तृहरी मेला", "Bharthari", "Alwar", "A", "Unregistered", "3 Lakh", 300000, 30000, "PDF Page 65"),
    ("Gogamedi Mela", "गोगामेड़ी मेला", "Gogamedi", "Hanumangarh", "A", "Unregistered", "25 Lakh", 2500000, 11000, "PDF Page 65"),
    ("Mukam Mela", "मुकाम मेला", "Mukam", "Bikaner", "A", "Unregistered", "8-10 Lakh", 900000, 2500, "PDF Page 65"),

    # Category B Registered (PDF page 66)
    ("Jaswant Exhibition & Cattle Fair", "जसवंत प्रदर्शनी एवं पशु मेला", "Bharatpur", "Bharatpur", "B", "Registered", "4-5 Lakh", 450000, np.nan, "PDF Page 66"),
    ("Diggi Kalyanji Padyatra Mela", "डिग्गी कल्याणजी पद यात्रा मेला", "Diggi", "Tonk", "B", "Registered", "1.00 Lakh", 100000, np.nan, "PDF Page 66"),
    ("National Dussehra Mela", "राष्ट्रीय दशहरा मेला, विजय दशमी", "Kota", "Kota", "B", "Registered", "10.00 Lakh", 1000000, np.nan, "PDF Page 66"),
    ("Jeenmata Mela (Chaitra)", "जीणमाता मेला, दातारामगढ़", "Danta Ramgarh", "Sikar", "B", "Registered", "8-10 Lakh", 900000, np.nan, "PDF Page 66"),
    ("Shri Kapil Muni Mela", "श्री कपिलमुनी मेला", "Kolayat", "Bikaner", "B", "Registered", "7-8 Lakh", 750000, np.nan, "PDF Page 66"),
    ("Lohargal Mela", "लोहार्गल मेला", "Lohargal Dham", "Jhunjhunu", "B", "Registered", "4-5 Lakh", 450000, np.nan, "PDF Page 66"),
    ("Veer Bigga Ji Mela", "वीर बिग्गा जी मेला", "Bigga", "Bikaner", "B", "Registered", "4-5 Lakh", 450000, np.nan, "PDF Page 66"),
    ("Shri Masaniya Bhairavdham Mela", "श्री मसाणिया भैरवधाम मेला", "Rajgarh", "Ajmer", "B", "Registered", "8-10 Lakh", 900000, np.nan, "PDF Page 66"),
    ("Jaljhulani Mela Charbhuja", "जलझूलनी मेला, चारभुजा", "Charbhuja", "Rajsamand", "B", "Registered", "3-4 Lakh", 350000, np.nan, "PDF Page 66"),
    ("Hariyali Amavasya Mela", "हरियाली अमावस्या मेला", "Fatehsagar", "Udaipur", "B", "Registered", "4-5 Lakh", 450000, np.nan, "PDF Page 66"),
    ("Dussehra Diwali Mela", "दशहरा दीपावली मेला", "Town Hall", "Udaipur", "B", "Registered", "8-10 Lakh", 900000, np.nan, "PDF Page 66"),
    ("Teerthraj Muchkund Mela", "तीर्थराज मचकुण्ड मेला", "Muchkund", "Dholpur", "B", "Registered", "7-8 Lakh", 750000, np.nan, "PDF Page 66"),
    ("Sitamata Mela", "सीतामाता मेला", "Pal", "Pratapgarh", "B", "Registered", "4-5 Lakh", 450000, np.nan, "PDF Page 66"),

    # Category B Unregistered (PDF page 66)
    ("Baba Mohanram Mela", "बाबा मोहनराम मेला, काली खोली", "Tijara", "Khairthal-Tijara", "B", "Unregistered", "8-10 Lakh", 900000, np.nan, "PDF Page 66"),
    ("Narayani Mataji Mela", "नारायणी माताजी का मेला", "Narayani", "Alwar", "B", "Unregistered", "2.00 Lakh", 200000, np.nan, "PDF Page 66"),
    ("Neelkanth Mahadev Shivratri Mela", "नीलकण्ठ महादेव शिवरात्रि मेला", "Begu", "Chittorgarh", "B", "Unregistered", "3.00 Lakh", 300000, np.nan, "PDF Page 66"),
    ("Sheetla Mata Mela", "शीतलामाता का मेला", "Chaksu", "Jaipur", "B", "Unregistered", "1.00 Lakh", 100000, np.nan, "PDF Page 66"),
    ("Nakoda Jain Tirth Mela", "नाकोड़ा जैन तीर्थ मेला", "Nakoda", "Balotra", "B", "Unregistered", "9-10 Lakh", 950000, np.nan, "PDF Page 66"),
    ("Kajli Teej Mela", "कजली तीज मेला", "Bundi", "Bundi", "B", "Unregistered", "3-4 Lakh", 350000, np.nan, "PDF Page 66"),
    ("Baba Ramdev Masooria Mela", "बाबा रामदेव मसूरिया मेला", "Masooria", "Jodhpur", "B", "Unregistered", "10-15 Lakh", 1250000, np.nan, "PDF Page 66"),
    ("Mehandipur Balaji Dussehra Mela", "मेहंदीपुर बालाजी दशहरा मेला", "Mehandipur", "Dausa", "B", "Unregistered", "2.00 Lakh", 200000, np.nan, "PDF Page 66"),

    # Iconic Destination SASCI & Swadesh Darshan (PDF page 25)
    ("Amer-Nahargarh Iconic Dev", "आमेर-नाहरगढ़ विकास", "Amer/Nahargarh", "Jaipur", "Infrastructure Project", "SASCI Approved", "₹49.31 Cr", np.nan, np.nan, "PDF Page 25"),
    ("Jal Mahal Iconic Dev", "जलमहल विकास", "Jal Mahal", "Jaipur", "Infrastructure Project", "SASCI Approved", "₹96.61 Cr", np.nan, np.nan, "PDF Page 25"),
    ("Shri Khatu Shyamji Temple Dev", "श्री खाटू श्यामजी मंदिर", "Khatu", "Sikar", "Infrastructure Project", "Swadesh Darshan 2.0", "₹87.87 Cr", np.nan, np.nan, "PDF Page 25"),
    ("Shri Karni Mata Temple Dev", "श्री करणी माता मंदिर", "Deshnoke", "Bikaner", "Infrastructure Project", "Swadesh Darshan 2.0", "₹22.57 Cr", np.nan, np.nan, "PDF Page 25"),
    ("Malaseri Dungari Dev", "मालासेरी डूंगरी", "Malaseri", "Bhilwara", "Infrastructure Project", "Swadesh Darshan 2.0", "₹48.73 Cr", np.nan, np.nan, "PDF Page 25"),
    ("Keshoraipatan Spiritual Experience", "केशोरायपाटन आध्यात्मिक अनुभव", "Keshoraipatan", "Bundi", "Infrastructure Project", "Swadesh Darshan 2.0", "₹21.65 Cr", np.nan, np.nan, "PDF Page 25")
]

df_dest = pd.DataFrame(dest_rows, columns=[
    "destination_name", "destination_name_hindi", "site_location", "district",
    "mela_category", "registration_status", "estimated_visitors_raw",
    "annual_visitors_midpoint", "weekly_visitors_midpoint", "source_page"
])
df_dest.to_csv("output/data/raw/tourist_destinations_raw.csv", index=False)
print("Saved output/data/raw/tourist_destinations_raw.csv")


# 8. Accommodation Data (RTDC & RSHCL, PDF pages 58, 62, 63)
# RTDC Units Summary
rtdc_unit_rows = [
    ("Hotels", 25, 0, 14, 39),
    ("Motels", 2, 0, 16, 18),
    ("Cafeteria", 1, 3, 4, 8),
    ("Yatrika", 0, 0, 3, 3),
    ("Janta Awas Griha", 0, 0, 1, 1),
    ("Palace on Wheels", 0, 1, 0, 1),
    ("Central Vista New Delhi", 0, 1, 0, 1),
    ("Transport Unit", 1, 0, 0, 1),
    ("Gandhi Vatika Jaipur", 0, 1, 0, 1),
    ("Mavtha Cafeteria Amber", 0, 1, 0, 1),
    ("Package Tour Unit", 1, 0, 0, 1)
]
df_rtdc_units = pd.DataFrame(rtdc_unit_rows, columns=[
    "unit_type", "operated_by_corporation", "on_lease_license", "closed_units", "total_units"
])
df_rtdc_units.to_csv("output/data/raw/rtdc_units_inventory_raw.csv", index=False)

# RTDC Occupancy Trends (PDF page 58)
rtdc_occ_rows = [
    ("2020-21", 18.92, 14.67, 0.78, 713, 1462),
    ("2021-22", 15.34, 15.74, 0.77, 713, 1462),
    ("2022-23", 26.20, 26.67, 1.14, 713, 1462),
    ("2023-24", 28.06, 27.02, 0.78, 713, 1462),
    ("2024-25", 29.77, 29.30, 1.34, 713, 1462),
    ("2025-26", 28.50, 25.88, 1.97, 713, 1462)  # up to Dec 2025
]
df_rtdc_occ = pd.DataFrame(rtdc_occ_rows, columns=[
    "financial_year", "room_occupancy_pct", "bed_occupancy_pct", 
    "tourist_arrivals_lakh", "lettable_rooms", "bed_capacity"
])
df_rtdc_occ.to_csv("output/data/raw/rtdc_occupancy_capacity_raw.csv", index=False)

# RTDC Departmental Revenue & Expenditure (PDF page 62)
rtdc_fin_rows = [
    ("Accommodation (Awas)", 1502.29, 153.53, 1275.05, 221.64),
    ("Food (Bhojan)", 2312.92, 1296.93, 2083.22, 1179.91),
    ("Bar", 566.82, 283.43, 433.81, 212.55),
    ("Counter", 48.13, 0.00, 46.15, 0.00),
    ("Transport", 452.91, 364.64, 250.34, 199.31),
    ("Boating", 61.86, 0.00, 57.03, 0.00),
    ("Palace on Wheels", 500.04, 76.36, 375.00, 60.60),
    ("IMFL Shops", 4983.29, 4682.48, 3017.97, 2809.11),
    ("Non-operating Income", 164.81, 0.00, 94.62, 0.00),
    ("Miscellaneous Income", 137.37, 0.00, 103.40, 0.00),
    ("General Unit Expenses", 0.00, 2085.29, 0.00, 1630.81),
    ("Maintenance (Unit)", 0.00, 148.49, 0.00, 98.10),
    ("Maintenance (Works Section)", 97.75, 169.07, 69.18, 116.59),
    ("Interest & Tax", 0.00, 780.83, 0.00, 363.77),
    ("Head Office & Admin", 0.00, 743.65, 0.00, 557.67),
    ("Depreciation", 0.00, 175.00, 0.00, 123.75),
    ("Provision", 0.00, 600.00, 0.00, 412.50)
]
df_rtdc_fin = pd.DataFrame(rtdc_fin_rows, columns=[
    "department_head", "income_2024_25_lakh", "expenditure_2024_25_lakh",
    "income_2025_26_lakh", "expenditure_2025_26_lakh"
])
df_rtdc_fin.to_csv("output/data/raw/rtdc_financials_raw.csv", index=False)

# RSHCL Financial Performance (PDF page 63)
rshcl_rows = [
    ("Income", 825.94, 734.43),
    ("Expenditure", 692.10, 631.75),
    ("Operating Profit", 133.84, 102.68),
    ("Depreciation & Adjustments", -10.10, -10.00),
    ("Net Profit", 123.74, 92.68)
]
df_rshcl = pd.DataFrame(rshcl_rows, columns=["metric", "amount_2024_25_lakh", "amount_2025_26_lakh"])
df_rshcl.to_csv("output/data/raw/rshcl_financials_raw.csv", index=False)
print("Saved accommodation datasets")


# 9. Tourism Events & Calendar (PDF pages 32-35, 103 events in 2025)
events_rows = [
    (1, "Abhyutthanam Welfare Foundation", "Jaipur", "2025-01-04", "2025-01-05", "January", "Sponsored partnership"),
    (2, "Irrfan Theatre Festival", "Jaipur", "2025-01-06", "2025-01-08", "January", "Sponsored partnership"),
    (3, "Cultural Diaries - Albert Hall", "Jaipur", "2025-01-10", "2025-01-11", "January", "Cultural program"),
    (4, "Camel Festival", "Bikaner", "2025-01-10", "2025-01-12", "January", "Traditional festival"),
    (5, "Women & Child Dev Chintan Shivir", "Udaipur", "2025-01-10", "2025-01-12", "January", "Cultural support"),
    (6, "Kite Festival (Patang Mahotsav)", "Jaipur", "2025-01-14", "2025-01-14", "January", "Traditional festival"),
    (7, "Mahi Mahotsav", "Banswara", "2025-01-27", "2025-01-30", "January", "Regional festival"),
    (8, "Sawai Madhopur Foundation Day", "Sawai Madhopur", "2025-01-19", "2025-01-20", "January", "Foundation day"),
    (9, "IIFA Awards Press Conference", "Mumbai", "2025-01-24", "2025-01-24", "January", "Promotion event"),
    (10, "Cultural Diaries - Albert Hall", "Jaipur", "2025-01-24", "2025-01-25", "January", "Cultural program"),
    (11, "Sambhar Festival", "Sambhar, Jaipur", "2025-01-24", "2025-01-28", "January", "Regional festival"),
    (12, "Bharat Parv", "New Delhi", "2025-01-25", "2025-01-31", "January", "National event"),
    (13, "Nagaur Fair", "Nagaur", "2025-02-03", "2025-02-06", "February", "Traditional cattle fair"),
    (14, "Cultural Diaries - Albert Hall", "Jaipur", "2025-02-07", "2025-02-08", "February", "Cultural program"),
    (15, "Udaipur World Music Festival", "Udaipur", "2025-02-07", "2025-02-09", "February", "Music festival"),
    (16, "Surajkund Crafts Mela", "Haryana", "2025-02-07", "2025-02-23", "February", "National craft fair"),
    (17, "Beneshwar Fair", "Dungarpur", "2025-02-08", "2025-02-12", "February", "Tribal fair"),
    (18, "Maru Mahotsav (Desert Festival)", "Jaisalmer", "2025-02-09", "2025-02-12", "February", "Major state festival"),
    (19, "Vedaranya Heritage & Healing Festival", "Sikar", "2025-02-13", "2025-02-17", "February", "Sponsored partnership"),
    (20, "Jalore Mahotsav", "Jalore", "2025-02-15", "2025-02-17", "February", "Regional festival"),
    (21, "Bharatpur Foundation Day", "Bharatpur", "2025-02-19", "2025-02-19", "February", "Foundation day"),
    (22, "Rang Rajasthan - Rang Mastane", "Jaipur", "2025-02-19", "2025-02-23", "February", "Sponsored theatre"),
    (23, "Cultural Diaries - Albert Hall", "Jaipur", "2025-02-21", "2025-02-22", "February", "Cultural program"),
    (24, "21 Gun Salute Concours d'Elegance", "Jaipur", "2025-02-21", "2025-02-23", "February", "Vintage car rally"),
    (25, "Sambhar Holi Mahotsav", "Sambhar", "2025-03-07", "2025-03-14", "March", "Seasonal celebration"),
    (26, "IIFA Awards Ceremony", "Jaipur", "2025-03-08", "2025-03-09", "March", "Major event"),
    (27, "Fag Mahotsav - Nupur Sansthan", "Jaipur", "2025-03-09", "2025-03-09", "March", "Sponsored event"),
    (28, "Brij Holi Mahotsav", "Bharatpur", "2025-03-09", "2025-03-10", "March", "Traditional festival"),
    (29, "Dhulandi Mahotsav", "Jaipur", "2025-03-13", "2025-03-13", "March", "Traditional festival"),
    (30, "Jodhpur Jazz & Safari", "Jodhpur", "2025-03-13", "2025-03-14", "March", "Sponsored music event"),
    (31, "Dhulandi Mahotsav", "Pushkar", "2025-03-14", "2025-03-14", "March", "Traditional festival"),
    (32, "Kurja Mahotsav", "Jodhpur", "2025-03-17", "2025-03-17", "March", "Regional festival"),
    (33, "Prem Bhaya Mahotsav", "Jaipur", "2025-03-21", "2025-03-23", "March", "Sponsored event"),
    (34, "Cultural Diaries - Albert Hall", "Jaipur", "2025-03-21", "2025-03-22", "March", "Cultural program"),
    (35, "Shekhawati Utsav", "Sikar", "2025-03-22", "2025-03-23", "March", "Regional festival"),
    (36, "Rajasthan Day Celebrations", "Jaipur & Statewide", "2025-03-30", "2025-03-30", "March", "State festival"),
    (37, "Mahavir Ji Mela", "Sawai Madhopur / Karauli", "2025-04-10", "2025-04-10", "April", "Religious fair"),
    (38, "Cultural Diaries - Albert Hall", "Jaipur", "2025-04-18", "2025-04-19", "April", "Cultural program"),
    (39, "Raising Day Bharatpur", "Bharatpur", "2025-04-12", "2025-04-12", "April", "Celebration"),
    (40, "IPSWWA Cultural Event", "New Delhi", "2025-04-26", "2025-04-26", "April", "Out-of-state support"),
    (41, "GITB Cultural Presentation", "Jaipur", "2025-05-04", "2025-05-04", "May", "Travel trade mart"),
    (42, "Summer Festival (Grishma Samaroh)", "Mount Abu", "2025-05-17", "2025-05-19", "May", "Seasonal festival"),
    (43, "Vande Ganga Jal Sanrakshan Abhiyan", "Ajmer", "2025-06-09", "2025-06-09", "June", "Public campaign"),
    (44, "International Yoga Day", "Statewide", "2025-06-21", "2025-06-21", "June", "National day"),
    (45, "Bundi Foundation Day", "Bundi", "2025-06-24", "2025-06-24", "June", "Foundation day"),
    (46, "Hanumangarh Foundation Day", "Hanumangarh", "2025-07-12", "2025-07-12", "July", "Foundation day"),
    (47, "Jagannath Ji Mela", "Alwar", "2025-07-16", "2025-07-18", "July", "Religious fair"),
    (48, "Teej Festival", "Bikaner House, New Delhi", "2025-07-23", "2025-07-29", "July", "Publicity event"),
    (49, "Rakhi & Teej Mela (Laghu Udyog Bharti)", "Jaipur", "2025-07-26", "2025-07-28", "July", "Craft support"),
    (50, "Teej Mahotsav", "Jaipur", "2025-07-27", "2025-07-28", "July", "Traditional festival"),
    (51, "Teej Mela - Pundrik Park", "Jaipur", "2025-07-27", "2025-07-28", "July", "Traditional fair"),
    (52, "Meera Mahotsav", "Merta, Ajmer/Nagaur", "2025-07-30", "2025-08-06", "July-August", "Cultural festival"),
    (53, "Khairthal-Tijara Foundation Day", "Alwar/Tijara", "2025-08-07", "2025-08-07", "August", "Foundation day"),
    (54, "CM Residence Music Program", "Jaipur", "2025-08-09", "2025-08-09", "August", "Special event"),
    (55, "Veer Tejaji Mela", "Parbatsar, Nagaur/Ajmer", "2025-08-11", "2025-08-11", "August", "Traditional fair"),
    (56, "Kajli Teej Utsav", "Bundi", "2025-08-12", "2025-08-13", "August", "Traditional festival"),
    (57, "State Banquet Cultural Presentation", "New Delhi", "2025-08-19", "2025-08-19", "August", "State banquet"),
    (58, "National Statistical Office 75th Year", "Jaipur", "2025-08-20", "2025-08-20", "August", "Commemorative"),
    (59, "National Space Day Celebration", "Jaipur", "2025-08-23", "2025-08-23", "August", "National day"),
    (60, "Dahar Sen Jayanti", "Ajmer", "2025-08-25", "2025-08-25", "August", "Commemorative"),
    (61, "Gogamedi Mela", "Bikaner/Hanumangarh", "2025-08-30", "2025-08-31", "August", "Religious fair"),
    (62, "Baba Ramdev Mela", "Jaisalmer", "2025-09-02", "2025-09-02", "September", "Major religious fair"),
    (63, "Diggi Kalyan Ji Mela", "Tonk", "2025-09-03", "2025-09-03", "September", "Religious fair"),
    (64, "Cultural Diaries Anhad - Begum Parveen Sultana", "Jaipur", "2025-09-05", "2025-09-05", "September", "Classical concert"),
    (65, "Rajasthan Domestic Travel Mart (RDTM)", "Jaipur", "2025-09-12", "2025-09-14", "September", "Trade mart"),
    (66, "Judicial Officers Tour Cultural Event", "Sawai Madhopur", "2025-09-12", "2025-09-13", "September", "Cultural support"),
    (67, "Abhaneri Mahotsav", "Dausa", "2025-09-26", "2025-09-27", "September", "Heritage festival"),
    (68, "World Tourism Day - Anwar Khan Manganiyar", "Abhaneri, Dausa", "2025-09-27", "2025-09-27", "September", "World Tourism Day"),
    (69, "Kota Dussehra Mela", "Kota", "2025-10-02", "2025-10-17", "October", "Major festival"),
    (70, "Meera Mahotsav", "Chittorgarh", "2025-10-05", "2025-10-07", "October", "Cultural festival"),
    (71, "Marwar Mahotsav", "Jodhpur", "2025-10-06", "2025-10-07", "October", "Regional festival"),
    (72, "Thar Mahotsav", "Barmer", "2025-10-08", "2025-10-09", "October", "Regional festival"),
    (73, "Deeg Mahotsav", "Bharatpur/Deeg", "2025-10-10", "2025-10-10", "October", "Heritage festival"),
    (74, "Cultural Diaries Anhad - Ustad Shujaat Khan", "Jaipur", "2025-10-11", "2025-10-11", "October", "Classical concert"),
    (75, "State Tourism Ministers Conference", "Udaipur", "2025-10-14", "2025-10-14", "October", "National conference"),
    (76, "PM Kisan Samman Beneficiary Meet", "Bharatpur", "2025-10-18", "2025-10-18", "October", "Cultural support"),
    (77, "India Day Celebration LBSNAA", "Mussoorie", "2025-10-18", "2025-10-19", "October", "Out-of-state support"),
    (78, "Sri Ganganagar Foundation Day", "Bikaner/Sri Ganganagar", "2025-10-25", "2025-10-25", "October", "Foundation day"),
    (79, "Pushkar Fair", "Ajmer", "2025-10-30", "2025-11-05", "October-November", "Major international fair"),
    (80, "Rashtriya Ekta Diwas", "Jaipur", "2025-10-31", "2025-10-31", "October", "National day"),
    (81, "Vagad Mahotsav", "Dungarpur", "2025-11-01", "2025-11-03", "November", "Tribal festival"),
    (82, "Chandrabhaga Mela", "Jhalawar", "2025-11-04", "2025-11-06", "November", "Traditional fair"),
    (83, "Cultural Diaries Anhad - Pandit Ulhas Kashalkar", "Jaipur", "2025-11-08", "2025-11-08", "November", "Classical concert"),
    (84, "Bundi Mahotsav", "Bundi", "2025-11-08", "2025-11-10", "November", "Heritage festival"),
    (85, "Ghoomar Mahotsav", "Bikaner, Jaipur, Ajmer, Bharatpur, Jodhpur, Udaipur, Kota", "2025-11-19", "2025-11-19", "November", "Multi-district festival"),
    (86, "Jaipur Dance Conclave", "Jaipur", "2025-11-22", "2025-11-23", "November", "Dance festival"),
    (87, "Matsya Mela", "Alwar", "2025-11-25", "2025-11-27", "November", "Regional festival"),
    (88, "Kolayat Fair", "Bikaner", "2025-11-27", "2025-11-28", "November", "Religious fair"),
    (89, "Kumbhalgarh Festival", "Rajsamand", "2025-12-01", "2025-12-03", "December", "Heritage festival"),
    (90, "Pravasi Rajasthani Divas", "Jaipur", "2025-12-10", "2025-12-10", "December", "Diaspora event"),
    (91, "Khetri Virasat Divas", "Jhunjhunu", "2025-12-12", "2025-12-12", "December", "Heritage festival"),
    (92, "Supreme Court Judges Cultural Event", "Jaisalmer", "2025-12-12", "2025-12-14", "December", "Cultural support"),
    (93, "Cultural Diaries Anhad - Pt Ritesh & Rajnish Mishra", "Jaipur", "2025-12-13", "2025-12-13", "December", "Classical concert"),
    (94, "Heritage Daur", "Jaipur", "2025-12-14", "2025-12-14", "December", "Heritage event"),
    (95, "State Govt 2nd Year Exhibition", "JKK Jaipur", "2025-12-15", "2025-12-18", "December", "Exhibition"),
    (96, "Ranakpur Jawai Bandh Festival", "Pali", "2025-12-21", "2025-12-22", "December", "Eco-tourism festival"),
    (97, "Mangarh Dham Mela", "Banswara", "2025-12-22", "2025-12-23", "December", "Tribal memorial fair"),
    (98, "Maharaja Surajmal Memorial", "Bharatpur", "2025-12-24", "2025-12-25", "December", "Commemorative"),
    (99, "Banas Mahotsav", "Tonk", "2025-12-24", "2025-12-25", "December", "River festival"),
    (100, "Kala Mahotsav - Nanhe Kalakar", "Jaipur", "2025-12-24", "2025-12-25", "December", "Children arts"),
    (101, "Kurja Mahotsav", "Phalodi", "2025-12-26", "2025-12-27", "December", "Bird festival"),
    (102, "Sambhar Mahotsav", "Sambhar, Jaipur", "2025-12-27", "2025-12-31", "December", "Lake festival"),
    (103, "Winter Festival (Sharad Mahotsav)", "Mount Abu, Sirohi", "2025-12-29", "2025-12-30", "December", "Seasonal festival")
]
df_events = pd.DataFrame(events_rows, columns=[
    "event_id", "event_name", "location_district", "start_date", "end_date", "month", "event_type"
])
df_events.to_csv("output/data/raw/tourism_events_raw.csv", index=False)
print("Saved output/data/raw/tourism_events_raw.csv (103 events)")


# 10. Tourist Assistance Force (TAF) Deployment (PDF page 46) & Anti-Tout Actions (PDF page 47)
taf_rows = [
    (1, "Jaipur", 1, 4, 1, 1, 86, 93),
    (2, "Jodhpur", 0, 1, 0, 0, 12, 13),
    (3, "Jaisalmer", 0, 1, 0, 0, 20, 21),
    (4, "Bharatpur", 0, 1, 0, 0, 7, 8),
    (5, "Chittorgarh", 0, 1, 0, 0, 9, 10),
    (6, "Bikaner", 0, 1, 0, 0, 8, 9),
    (7, "Mount Abu (Sirohi)", 0, 1, 0, 0, 9, 10),
    (8, "Sawai Madhopur", 0, 0, 0, 0, 6, 6),
    (9, "Ajmer-Pushkar", 0, 1, 0, 0, 14, 15),
    (10, "Bundi", 0, 0, 0, 0, 5, 5),
    (11, "Jhalawar", 0, 0, 0, 0, 5, 5),
    (12, "Alwar", 0, 0, 0, 0, 8, 8),
    (13, "Kota", 0, 0, 0, 0, 6, 6),
    (14, "Dausa (Abhaneri)", 0, 0, 0, 0, 6, 6),
    (15, "Udaipur", 0, 1, 0, 0, 10, 11),
    (16, "Jhunjhunu", 0, 1, 0, 0, 8, 9),
    (17, "Sikar", 0, 0, 0, 0, 5, 5),
    (18, "Churu (Salasar)", 0, 0, 0, 0, 5, 5),
    (19, "Rajsamand (Nathdwara)", 0, 0, 0, 0, 5, 5)
]
df_taf = pd.DataFrame(taf_rows, columns=[
    "s_no", "district_unit", "coordinator", "supervisor", "steno_pa", "clerk", "security_guards", "total_strength"
])
df_taf.to_csv("output/data/raw/tourist_assistance_services_raw.csv", index=False)

# Anti-tout legal enforcement cases (PDF page 47)
tout_cases = [
    ("2022-23", 234, "Full Financial Year"),
    ("2023-24", 335, "Full Financial Year"),
    ("2024-25", 603, "Full Financial Year"),
    ("2025-26", 436, "Provisional up to Dec 2025")
]
df_tout = pd.DataFrame(tout_cases, columns=["financial_year", "tout_cases_registered", "reporting_period"])
df_tout.to_csv("output/data/raw/taf_enforcement_cases_raw.csv", index=False)
print("Saved tourist assistance datasets")


# 11. Data Quality Log
dq_log = [
    ("tourist_arrivals_historical", "Reporting cutoff", "2025 includes 12 full calendar months. Matches Appendix I total exactly.", "Verified"),
    ("tourist_arrivals_monthly", "Rounding / component sum", "Sum of monthly domestic (25,25,03,432) and foreign (19,45,068) equals total (25,44,48,500) exactly.", "Verified"),
    ("tourist_arrivals_district", "District coverage", "Contains all 41 administrative districts. Sum of 41 districts equals statewide total exactly.", "Verified"),
    ("foreign_tourist_india_rajasthan", "Provisional marker", "India FTA 2025 is provisional through Sept 2025 from Ministry of Tourism quarterly snapshot.", "Flagged"),
    ("tourism_budget_expenditure", "Provisional figures", "2025-26 budget expenditure is recorded through December 2025 (9 months). RE is not finalized in table.", "Flagged"),
    ("tourism_schemes_budget", "Token allocations", "Several minor budget heads have nominal Rs 0.01 lakh (token provision) for budget accounting.", "Documented"),
    ("tourist_destinations", "Estimated ranges", "Mela visitors are official estimates provided in ranges (e.g. 40-50 Lakh); converted to midpoints for ranking.", "Documented"),
    ("accommodation_data", "Operational status", "RTDC has 75 properties but 38 are closed, 7 on lease/license, and 30 operated by the corporation.", "Verified"),
    ("tourism_events", "Location consistency", "Some multi-city events (e.g. Ghoomar Mahotsav) list 7 divisions simultaneously.", "Documented"),
    ("tourist_assistance_services", "Cadre composition", "Out of 250 personnel, 234 are security guards deployed through REXCO; 19 districts covered.", "Verified")
]
df_dq = pd.DataFrame(dq_log, columns=["dataset", "issue_category", "description", "status"])
df_dq.to_csv("output/data/raw/data_quality_log.csv", index=False)
print("Saved output/data/raw/data_quality_log.csv")

print("\n--- Phase 1 & 2 Data Extraction Complete ---")
