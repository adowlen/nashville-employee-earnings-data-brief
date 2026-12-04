# Verification - Nashville Metro Government Employee Earnings brief, 2026-12-04

Python environment: system python3 (pandas 2.1.4, numpy, requests, matplotlib, Pillow verified importing together in one interpreter at run start).

## Thesis (story gate 13.1, recorded before the full analysis, in reviewer-notes.md)
Most Metro Nashville pay is regular pay, but overtime and other non-regular pay are concentrated in a small set of operating departments and job classes, and the non-regular share has moved by fiscal year. The findings support it as written; no refinement was needed.

## Pre-flight audit
Script: code/audit.py. Output: data/audit_output.txt. Result: AUDIT PASS, run before build_stats, charts, and prose.

- Zero/null sentinel handling: pay fields are heavily null where a component does not apply (Overtime_Pay null on 172,937 rows, Supplemental_Pay on 159,764, Longevity on 221,513, Payouts on 254,018, Other_Pay on 187,569, Regular_Pay on 6,679, Total_Pay on 1,578). Null components are never bucketed as values; they contribute nothing to component sums, and rows with no Total_Pay are excluded from every share numerator AND denominator and counted. The Bonuses field is a STRING field: a dash on 26,838 rows and blanks are the no-bonus recording, parsed to null after stripping commas and spaces; 26,721 rows parse to a numeric bonus.
- Total vs components (the brief's basis): the seven components sum to Total_Pay within $0.02 on 303,250 of 303,254 total-carrying rows; 4 rows mismatch (largest difference $1,299.96). On the 4,294 complete-case rows (every component non-null) the sum matches exactly on every row. Basis, stated in the brief: Total_Pay as recorded is the denominator for every share.
- Matched-vs-excluded sample: the excluded population differs systematically and is flagged prominently in the brief: all 1,578 no-total rows fall in FY2023 and carry $49,252,764.38 in component pay; FY2023 shares use its 29,682 total-carrying rows, and the FY2023 total-pay dip is partly this exclusion.
- Numerator/denominator unit agreement: every share is component dollars over Total_Pay dollars for the same stated population (same fiscal year, unit, or job class); asserted in the audit basis and reproduced by the independent verifier.
- Categorical exhaustiveness: audit records Counters for Fiscal_Year (11 years, 2015-2025), Home_Business_Unit (1,875 raw spellings; trailing-space variants reduce to 1,167 stripped units, and build_stats groups on the stripped value), and Job_Class (3,348 spellings, including case variants, ranked as recorded). No hardcoded categorical filter is used anywhere; share rankings are restricted to groups with 100 or more records.
- Negative values: present in small counts and included as recorded (Regular_Pay 19 rows, Overtime_Pay 67, Supplemental_Pay 119, Payouts 15, Other_Pay 69); Total_Pay has no negative or zero values (minimum $0.01).
- Unit of observation: one row is one earnings record, NOT strictly one employee-year: 2,946 rows sit in 1,444 duplicate name+year+unit+job groups; 23,141 name+year combinations carry more than one row; 278,944 distinct name+year combinations and 106,651 distinct names. The brief states this honestly and counts records, not employees.

## Join hygiene (Section 10.2)
- No external join is performed; all groupings are internal to the single service.
- Physical scale: 304,832 records across 11 fiscal years, 1,167 stripped business units, and 3,348 job class spellings; $12,487,610,257.45 in recorded total pay on usable rows, printed alongside the shares in the brief.
- Built-in internal control group: the component-sum identity itself - on total-carrying rows the seven components reproduce Total_Pay within $0.02 on 303,250 of 303,254 rows, and the independent verifier's csv-only recomputation reproduces stats.json exactly (data/verify_independent_output.json).

## Methods checklist (Section 3)
- Base rates and exposure: shares are dollar shares over the full recorded population of each stated group, not samples. The service records pay only - no hours, headcount, or vacancy exposure denominator exists in it; the brief states this in the alternative-explanations section and implies no per-hour or per-employee pattern.
- Direction of causality: no causal claim is made; figures are described, not attributed, and the "What this might mean" section carries the strongest alternatives (hours vs rates vs vacancies vs reclassification; recording practice) alongside the reading.
- Category and definition changes over the window: checked. Recording-practice changes are visible in the file itself: the Bonuses text format, trailing-space unit spellings (1,875 raw vs 1,167 stripped), job-title case variants, and the 1,578 FY2023 no-total records are all flagged in the brief; long-window movement is presented with that caveat.
- Exact date range: fiscal years 2015 through 2025 as recorded in the service's Fiscal_Year field, stated in the brief, stats.json, and Methods.
- Joins: none. Match-rate item not applicable.
- Small counts: unit and job-class share rankings are restricted to groups with 100 or more records; every share is printed with its record count; the three highest-share job classes (174, 142, and 143 records) are flagged as small classes at the point of use.
- Official definitions: pay-component labels (Regular, Overtime, Supplemental, Longevity, Bonuses, Payouts, Other) and unit and job-class names are the service's own field names and values, used as recorded.

## Independent verification
Script: code/verify_independent.py (separate csv-only implementation, standard library). Output: data/verify_independent_output.json. PASS: all 10 checks pass - rows 304,832; usable rows 303,254; pooled total $12,487,610,257.45; pooled regular share 93.04 percent; pooled overtime share 2.93 percent; FY2025 total $1,596,821,423.47 and overtime share 3.43 percent; component-mismatch rows exactly 4; top overtime unit FIR USD Fire Operations at $30,466,243.71; all no-total rows in FY2023.

## Sync gate (Section 10.3)
- README dependency list matches code imports (requests/pandas for pull; pandas/numpy for audit and build; matplotlib for charts; Pillow for hero composite; standard library only for the verifier).
- Every number in brief-draft.md cross-checked against stats.json after the final build_stats run, including derived figures (111,098,471.08 / 1,596,821,423.47 = 6.96%; 51,850,127.16 / 365,673,177.24 = 14.18%; 55,386,952.30 / 365,673,177.24 = 15.15%).

## Story gate (Section 13)
- Thesis: above, recorded before the full analysis.
- Cold reader: COMPLETED 2026-12-04 (fresh reader, finished brief only). Return: (1) Point: "Nashville Metro government pays almost entirely in regular salary - about 93% over 2015-2025 - with the remaining sliver of overtime and other extra pay heavily concentrated in a handful of round-the-clock jobs like police, fire/EMS, 911, school buses, and water plants, and slowly creeping up over time." (2) Most memorable number: "Police Officer 2 alone accounts for $55,386,952.30 in pooled overtime, 15.15% of all Metro overtime." (3) Bored/lost: the opening methods paragraphs (row definition, duplicates, Bonuses field, FY2023 exclusions) spent attention on caveats before the pooled split arrived. Story gate PASS after a structure fix: the returned point matches the recorded thesis in substance; the memorable number is the thesis's concentration finding, and the one-line summary was revised (structure only, no figure changed) to carry that concentration figure in the lede so the headline and the memorable number align. The bored point is recorded; no figure was changed.
- Human-scale conversion: headline carries one, labeled derived - FY2025 non-regular pay averages $304,379.37 per day, of which overtime averages $150,262.41 per day (stats.json human_scale_derived).

## Hero check
hero.png was viewed after compositing: generated illustration (night-shift fire crew, ambulance crew, school bus driver, and water crew under amber streetlights, with a glowing teal payroll ledger in the foreground - the overtime-carrying operations drawn as a scene), headline composited over a gradient scrim in the clean dark top field, all four lines fully inside the frame and legible. PASS. Source art in hero_source/.

## Chart check
All four charts were viewed after rendering (pay split by year, overtime by year, top units by overtime dollars, top job classes by overtime share). Renders are clean with no clipping; every chart labels its basis (shares of recorded Total_Pay, pooled dollars, or share of the group's own pay).

## Privacy check
The brief names no individual employee. Employee_Name appears only in the raw data file, as published by Metro; every figure in the brief, charts, and stats is an aggregate by fiscal year, business unit, or job class.
