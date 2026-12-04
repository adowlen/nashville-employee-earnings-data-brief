# Nashville Metro Government Employee Earnings - How Metro Pay Splits, FY2015-FY2025 (Machine Readable brief, 2026-12-04)

Analysis of Metro Nashville's Metro Government Employee Earnings Table (304,832 earnings records, fiscal years 2015-2025, pulled 2026-12-04): how recorded total pay splits into regular, overtime, supplemental, longevity, bonuses, payouts, and other pay, by fiscal year, business unit, and job class. All figures are aggregates; no individual employee is named. 1,578 FY2023 records record no Total_Pay and are excluded from every share.

## Contents
- brief-draft.md - the brief
- stats.json - every figure in the brief
- sources.md - per-figure source audit
- verification.md - pre-flight audit record, methods checklist, verification ledger, story gate
- reviewer-notes.md - thesis (recorded before analysis) and challenge list
- charts/ - four data charts (matplotlib)
- hero.png - generated illustration with composited headline
- code/ - pull_data.py, audit.py, build_stats.py, charts.py, verify_independent.py, hero_composite.py
- data/ - earnings_raw.csv (304,832 rows), audit_output.txt, pull_log.json, verify_independent_output.json

## Dependencies (matches code imports, sync gate section 10.3)
- pull_data.py: requests, pandas (plus standard library json)
- audit.py: pandas, numpy (plus standard library json, collections)
- build_stats.py: pandas, numpy (plus standard library json)
- charts.py: matplotlib (plus standard library json)
- verify_independent.py: standard library only (csv, json, collections)
- hero_composite.py: Pillow (plus standard library glob)

## Reproduce
python3 code/pull_data.py && python3 code/audit.py && python3 code/build_stats.py && python3 code/verify_independent.py && python3 code/charts.py

## License
Brief text and derived data products: CC BY 4.0 (see LICENSE). Underlying records are Metro Nashville government open data.

## Reuse and citation
Please cite: Machine Readable, "Nashville Metro payroll: 6.96 percent of FY2025 pay was not regular pay" (2026-12-04), https://github.com/adowlen/nashville-employee-earnings-data-brief

Part of Machine Readable: https://adowlen.github.io/machine-readable/
