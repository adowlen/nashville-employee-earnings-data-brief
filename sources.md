# Sources - Nashville Metro Government Employee Earnings brief, 2026-12-04

Single primary source for every figure: **Metro Government Employee Earnings Table (Metro_Government_Employee_Earnings_Table_view, ArcGIS FeatureServer layer 0)**, Metropolitan Government of Nashville and Davidson County, https://services2.arcgis.com/HdTo6HJqh92wn4D8/ArcGIS/rest/services/Metro_Government_Employee_Earnings_Table_view/FeatureServer/0 - pulled 2026-12-04, server count 304,832, pulled rows 304,832 (data/earnings_raw.csv, data/pull_log.json). All shares are derived from this service and labeled derived in the brief.

| Figure in brief | Fields | Basis |
|---|---|---|
| 304,832 rows; fiscal years 2015-2025; 278,944 name+year combinations; 106,651 names | Employee_Name, Fiscal_Year | All rows |
| 303,254 usable rows; 1,578 excluded (all FY2023, $49,252,764.38 in component pay) | Total_Pay null check; component fields | Rows recording a Total_Pay |
| Components sum to Total_Pay within $0.02 on 303,250 of 303,254 rows | Regular_Pay, Overtime_Pay, Supplemental_Pay, Longevity, Bonuses (text, parsed), Payouts, Other_Pay, Total_Pay | Audit, code/audit.py |
| Pooled split: $12,487,610,257.45 total; 93.04% regular; 2.93% overtime; 2.06% supplemental | Same pay fields | All usable rows, FY2015-FY2025 |
| FY2025: $1,596,821,423.47 total; $111,098,471.08 non-regular (6.96%); $54,845,778.84 overtime (3.43%) | Same pay fields | Fiscal_Year = 2025, 32,201 records |
| FY2015 overtime 2.75% ($24,300,719.37 of $882,524,316.19); FY2019 non-regular low 5.85%; FY2021 high 8.20% | Same pay fields | Per-year blocks in stats.json |
| Top units by overtime (FIR USD Fire Operations $30,466,243.71; FIR GSD EMS Operations $21,383,883.45; MNPS Special Ed Bus Sub $18,590,686.11) | Home_Business_Unit (stripped), Overtime_Pay, Total_Pay | Usable rows with a recorded unit, pooled |
| Top job classes by overtime (Police Officer 2 $55,386,952.30, 15.15% of pooled overtime) | Job_Class, Overtime_Pay, Total_Pay | Usable rows, pooled, classes as recorded |
| Human scale: FY2025 non-regular $304,379.37 per day; overtime $150,262.41 per day | FY2025 totals divided by 365 | Derived, labeled derived |

No second dataset is used. No figure is taken from any other publication.
