# Nashville Metro payroll: 6.96 percent of FY2025 pay was not regular pay

**One-line summary:** In fiscal year 2025, Metro Nashville recorded $1,596,821,423.47 in total pay across 32,201 earnings records, of which $1,485,722,952.39 (93.04 percent, derived) was regular pay and $111,098,471.08 (6.96 percent, derived) was overtime, supplemental, longevity, bonuses, payouts, and other pay combined, with overtime alone at $54,845,778.84 (3.43 percent, derived); pooled across FY2015 to FY2025, overtime is concentrated in a small set of operating units and job classes, with the single job class Police Officer 2 carrying $55,386,952.30 (15.15 percent, derived) of all pooled overtime.

Start with what this dataset counts. Machine Readable pulled the full Metro Government Employee Earnings Table from Metro Nashville's ArcGIS service on December 4, 2026; the pulled row count matches the server's own count exactly (304,832). One row is one earnings record for a named employee in one fiscal year, carrying that record's pay split into regular, overtime, supplemental, longevity, bonuses, payouts, and other pay, plus a recorded total. A row is not always one employee for one year: 2,946 rows sit in 1,444 groups that share the same name, fiscal year, business unit, and job class, and 23,141 name-and-year combinations carry more than one row (a person recorded under more than one unit or job, or in split records). The service holds 278,944 distinct name-and-year combinations and 106,651 distinct names across fiscal years 2015 to 2025. Every count in this brief is a record count, not an employee count, and no individual employee is named: all figures are aggregates by fiscal year, business unit, or job class.

The recorded total is the basis for every share. The seven pay components sum to the recorded Total_Pay within two cents on 303,250 of the 303,254 rows that record a total (verified in the audit; the Bonuses field is a text field, parsed after removing commas and spaces, with a dash recorded on 26,838 rows as the no-bonus value). The remaining 1,578 rows record no Total_Pay at all. All 1,578 fall in fiscal year 2023 and carry $49,252,764.38 in recorded component pay (derived from the component sums), but no total, so they are excluded from every share in this brief and counted here and in Methods. Fiscal year 2023 figures below describe its 29,682 total-carrying rows only, and the recorded dip in that year's total pay is partly this exclusion.

## The pooled split, fiscal 2015 to 2025

Across all 11 fiscal years, the 303,254 total-carrying records sum to $12,487,610,257.45 in recorded total pay (shares derived):

- Regular pay: $11,618,071,408.48 - 93.04 percent.
- Overtime pay: $365,673,177.24 - 2.93 percent.
- Supplemental pay: $257,034,434.34 - 2.06 percent.
- Other pay: $109,959,403.46 - 0.88 percent.
- Payouts: $64,719,714.76 - 0.52 percent.
- Longevity: $38,919,882.92 - 0.31 percent.
- Bonuses: $33,234,793.04 - 0.27 percent.

Non-regular pay pooled is $869,538,848.97, or 6.96 percent of the pooled total (derived). Overtime appears on 112,166 of the 303,254 records (36.99 percent, derived): most records record no overtime, and the overtime total is carried by a minority of records concentrated in the units and job classes below.

## How the split moved by fiscal year

The regular share stayed in a narrow band, between 91.80 and 94.15 percent, in every fiscal year. The movement inside the remainder:

- Overtime's share rose from 2.75 percent in FY2015 ($24,300,719.37 of $882,524,316.19) to 3.43 percent in FY2025 ($54,845,778.84 of $1,596,821,423.47). Recorded overtime dollars more than doubled over the window while recorded total pay rose by about 81 percent (derived).
- The non-regular share was lowest in FY2019 (5.85 percent) and highest in FY2021 (8.20 percent), when regular pay's share fell to 91.80 percent, its lowest in the window; supplemental pay's share rose from 1.50 percent in FY2019 to 2.87 percent in FY2023 before returning to 2.20 percent in FY2025.
- The share of records carrying any overtime rose from 35.58 percent in FY2015 to 41.22 percent in FY2025 (13,273 of 32,201 records).
- FY2023 is not comparable as a total: its recorded total ($1,141,613,201) sits below FY2022's ($1,196,907,959) in part because 1,578 of its records record no total and are excluded, as stated above. Its shares are computed on the same total-carrying basis as every other year.

Human scale (derived): FY2025 non-regular pay averages $304,379.37 per day across the year, of which overtime averages $150,262.41 per day (each derived by dividing the fiscal year total by 365).

## Where the overtime sits: business units

Business unit is the service's Home_Business_Unit field, grouped after stripping trailing spaces (1,875 raw spellings reduce to 1,167 units; 31,499 records record no unit and appear in no unit ranking). Pooled across FY2015 to FY2025, the largest overtime totals sit in round-the-clock operating units (overtime dollars; share of that unit's own total pay in parentheses, derived):

- FIR USD Fire Operations: $30,466,243.71 (6.15 percent of the unit's total; 7,783 records).
- FIR GSD EMS Operations: $21,383,883.45 (9.33 percent; 3,975 records).
- MNPS Special Ed Bus Sub: $18,590,686.11 (18.18 percent; 3,615 records).
- ECC 911 Comm Sys Key Product: $12,296,881.16 (10.86 percent; 2,556 records).
- MNPS Bus Drivers: $10,921,239.24 (12.81 percent; 2,748 records).
- W&S Water Maint Key Day Crew: $8,717,090.34 (13.20 percent; 1,433 records).

The two fire and EMS units together hold $51,850,127.16, or 14.18 percent of all pooled overtime (derived), on 11,758 of 303,254 records. Ranked by overtime's share of the unit's own pay (units with 100 or more records), the highest shares are PAR Park Police Patrols at 21.51 percent (238 records), W&S Omohundro Operations at 19.75 percent (273 records), and MNPS Special Ed Bus Sub at 18.18 percent (3,615 records). Dollar rank and share rank name different units: the fire operations unit is first in dollars and records an overtime share of 6.15 percent, below the school-bus and water units' shares.

## Where the overtime sits: job classes

The service records 3,348 job class spellings, including case variants of the same title (for example, title-case and upper-case spellings of teacher titles); classes are ranked as recorded. By pooled overtime dollars:

- Police Officer 2: $55,386,952.30 (6.86 percent of the class's total; 13,255 records) - the largest single class total, 15.15 percent of all pooled overtime (derived).
- Police Sergeant: $17,544,066.29 (6.44 percent; 3,438 records).
- Driver Bus: $15,430,968.13 (16.10 percent; 2,178 records).
- Fire Fighter 2: $13,865,673.32 (5.52 percent; 4,216 records).
- Fire Captain: $12,923,052.70 (7.20 percent; 2,108 records).
- Correctional Officer 2: $12,390,548.63 (11.15 percent; 2,609 records).

By overtime's share of the class's own pay (classes with 100 or more records), the highest are Treatment Plant Shift Supv at 24.35 percent (174 records; overtime on 98.28 percent of its records), Park Police 2 at 20.97 percent (142 records), and Treatment Plant Tech 3 at 20.04 percent (143 records). These three classes are printed with their record counts: each is a small class, and their shares describe those classes only.

## What this might mean

One reading of the pattern is that overtime in Metro government is a standing feature of a small set of continuous operations - fire, EMS, 911, school transportation, water and wastewater, and police patrol - rather than a spread across the whole payroll: the top two units hold 14.18 percent of pooled overtime, the top class alone holds 15.15 percent, and the classes where overtime exceeds a fifth of pay are shift-based plant and patrol classes. On that reading, the overtime line in the Metro budget is mostly a staffing-pattern figure for those operations, and it moves when their rosters, vacancies, or service hours move.

The strongest alternative explanation is that the table records pay, not hours or headcount: an overtime share can rise because overtime hours rose, because the overtime rate rose with regular wages, because vacancies shifted work onto remaining staff, or because a unit's work was reclassified between regular and supplemental categories, and this service records none of those. A second alternative is recording practice: the Bonuses field is text with inconsistent formatting, business units carry trailing-space spelling variants, job titles carry case variants, and one fiscal year (2023) carries 1,578 records with components but no total, so part of any long-window movement could be how pay was recorded rather than how it was earned. The dataset alone cannot separate these readings, and this brief does not.

## Who can act

- **Metro Department of Finance (Office of Management and Budget)**, which builds the Metro operating budget: the lever is presenting overtime and supplemental pay by business unit and job class, in the form published here, alongside the regular-pay line in budget materials, so the units carrying the overtime total are visible when their budgets are set. Cost class: low-cost operational change. Outcome measure: the unit-level overtime shares in this same service on a later pull, and the presentation identified in budget materials.
- **Metro Council Budget and Finance Committee**, which reviews department budgets: the lever is requesting, for the units and classes named here, the hours and vacancy figures that this pay table does not contain, so an overtime share can be read against staffing. Cost class: low-cost operational change. Outcome measure: the committee record of the request, and hours or vacancy reporting published by the named departments.
- **Metro Nashville open data program (data.nashville.gov / NashvilleOpenData)**, which publishes this service: the lever is recording a Total_Pay for the 1,578 FY2023 records that carry components but no total, publishing the Bonuses field as a numeric field, and documenting the trailing-space and case variants in unit and job class names in the service metadata. Cost class: low-cost operational change. Outcome measure: the field completeness and formatting of this service on a later pull.

## Methods

- Snapshot: Metro Government Employee Earnings Table (Metro_Government_Employee_Earnings_Table_view, ArcGIS FeatureServer layer 0), Metropolitan Government of Nashville and Davidson County, pulled December 4, 2026; server count 304,832, pulled rows 304,832. Fiscal years recorded: 2015 to 2025.
- Unit: one row is one earnings record for a named employee in one fiscal year. Record counts are not employee counts: 278,944 distinct name-and-year combinations and 106,651 distinct names appear in the file; 2,946 rows sit in 1,444 duplicate name-plus-year-plus-unit-plus-job groups. No individual employee is named anywhere in this brief; aggregation is by fiscal year, business unit, and job class only.
- Basis: Total_Pay as recorded is the denominator of every share. Components sum to Total_Pay within $0.02 on 303,250 of 303,254 total-carrying rows (audit, code/audit.py); the 4 remaining rows differ by at most $1,299.96. Null pay components contribute nothing to component sums. The 1,578 rows with no Total_Pay (all FY2023, $49,252,764.38 in component pay, derived) are excluded from every share and counted at the point of use.
- Bonuses: the service records Bonuses as a text field. Values were parsed after removing commas and surrounding spaces; a dash (26,838 rows) and blanks are the no-bonus recording and contribute zero. Parsed bonuses appear on 26,721 rows.
- Business units are grouped after stripping trailing spaces (1,875 raw spellings, 1,167 stripped units); 31,499 records record no unit and are excluded from unit rankings only. Job classes are ranked as recorded, including case variants (3,348 spellings).
- Negative values exist in small numbers in the source (for example, 67 records record negative overtime and 19 record negative regular pay) and are included as recorded; no record records a negative or zero Total_Pay.
- Small counts: share rankings for units and job classes are restricted to groups with 100 or more records, and every share in the brief is printed with its record count.
- Causality: no causal claim is made. The brief describes recorded pay splits; it does not attribute any figure to staffing levels, vacancies, policy, or service demand, because the service records none of those.
- Full audit, join-hygiene, and verification records: verification.md and sources.md in this package; every figure reproduces from data/earnings_raw.csv.
