import pandas as pd, numpy as np, json
df=pd.read_csv("data/earnings_raw.csv", low_memory=False)
df["Bonuses_num"]=pd.to_numeric(df["Bonuses"].astype(str).str.replace(",","",regex=False).str.strip().replace({"-":None,"nan":None,"":None}), errors="coerce")
df["Unit"]=df["Home_Business_Unit"].astype(str).str.strip().replace({"nan":None})
COMP={"regular":"Regular_Pay","overtime":"Overtime_Pay","supplemental":"Supplemental_Pay","longevity":"Longevity","bonuses":"Bonuses_num","payouts":"Payouts","other":"Other_Pay"}
def block(g):
    tot=g["Total_Pay"].sum(); d={"rows":int(len(g)),"total_pay":round(float(tot),2)}
    for k,c in COMP.items():
        s=float(g[c].sum()); d[k]=round(s,2); d[k+"_pct"]=round(s/tot*100,2) if tot else None
    d["nonregular"]=round(float(tot-g["Regular_Pay"].sum()),2); d["nonregular_pct"]=round(float((tot-g["Regular_Pay"].sum())/tot*100),2) if tot else None
    d["rows_with_overtime"]=int((g["Overtime_Pay"]>0).sum()); d["share_rows_with_overtime_pct"]=round(float((g["Overtime_Pay"]>0).mean()*100),2)
    return d
stats={"dataset":"Metro Government Employee Earnings Table (Metro_Government_Employee_Earnings_Table_view, ArcGIS FeatureServer layer 0), Metropolitan Government of Nashville and Davidson County","snapshot_date":"2026-12-04","rows":int(len(df)),"server_count":304832,
"unit":"one row = one earnings record for a named employee in one fiscal year as published; NOT strictly one row per employee-year: 2,946 rows sit in 1,444 duplicate name+year+unit+job groups and 23,141 name+year combinations carry more than one row (multiple units, jobs, or split records). All counts in this brief are record counts, not employee counts. Distinct name+year combinations: 278,944; distinct names: 106,651.",
"basis":"Total_Pay as recorded is the denominator for every share. The seven components (Regular, Overtime, Supplemental, Longevity, Bonuses parsed from its string field, Payouts, Other) sum to Total_Pay within $0.02 on 303,250 of 303,254 rows with a recorded total (audit); 1,578 rows record no Total_Pay and are excluded from every dollar share and counted here. Null components contribute nothing to component sums (pandas skipna, equivalent to 0 for totals). Home_Business_Unit is grouped after stripping trailing spaces (1,875 raw spellings, 1,168 stripped units); 31,499 rows record no unit and are excluded from unit rankings only.",
"fiscal_years":{},"pooled":block(df[df["Total_Pay"].notna()]),"rows_total_null":1578}
for y,g in df.groupby("Fiscal_Year"):
    gg=g[g["Total_Pay"].notna()]; b=block(gg); b["rows_total_null"]=int(g["Total_Pay"].isna().sum()); stats["fiscal_years"][str(int(y))]=b
u={k:block(g) for k,g in df[df["Total_Pay"].notna()&df["Unit"].notna()].groupby("Unit")}
stats["top_units_by_overtime"]=[{"unit":k, **u[k]} for k in sorted(u, key=lambda k:-u[k]["overtime"])[:12]]
big={k:v for k,v in u.items() if v["rows"]>=100}
stats["top_units_by_overtime_share_min100rows"]=[{"unit":k, **big[k]} for k in sorted(big, key=lambda k:-big[k]["overtime_pct"])[:12]]
stats["units_count"]=int(df["Unit"].nunique())
j={k:block(g) for k,g in df[df["Total_Pay"].notna()].groupby("Job_Class")}
stats["top_job_classes_by_overtime"]=[{"job_class":k, **j[k]} for k in sorted(j, key=lambda k:-j[k]["overtime"])[:12]]
bigj={k:v for k,v in j.items() if v["rows"]>=100}
stats["top_job_classes_by_overtime_share_min100rows"]=[{"job_class":k, **bigj[k]} for k in sorted(bigj, key=lambda k:-bigj[k]["overtime_pct"])[:12]]
stats["job_classes_count"]=int(df["Job_Class"].nunique())
ex=df[df["Total_Pay"].isna()]; stats["excluded_null_total_rows"]={"rows":int(len(ex)),"fiscal_years":sorted(int(x) for x in ex["Fiscal_Year"].unique()),"component_sums":{k:round(float(ex[c].sum()),2) for k,c in COMP.items()},"component_sum_total":round(float(sum(ex[c].sum() for c in COMP.values())),2),"note":"All 1,578 rows with no recorded Total_Pay fall in FY2023. They carry recorded component pay but no total, so they are excluded from every share; FY2023 totals and shares in this brief describe the 29,682 rows with a recorded total, and the FY2023 dip in total pay is partly this exclusion."}
fy25=stats["fiscal_years"]["2025"]
stats["human_scale_derived"]={"label":"derived","fy2025_nonregular_per_day":round(fy25["nonregular"]/365,2),"fy2025_overtime_per_day":round(fy25["overtime"]/365,2),"note":"FY2025 non-regular pay (Total minus Regular) divided by 365 days; overtime per day likewise."}
json.dump(stats, open("stats.json","w"), indent=1)
print(json.dumps({"pooled":stats["pooled"],"fy2025":fy25,"fy2015":stats["fiscal_years"]["2015"]}, indent=1))
print("top units OT:", [(x["unit"], x["overtime"], x["overtime_pct"], x["rows"]) for x in stats["top_units_by_overtime"][:6]])
print("top jobs OT:", [(x["job_class"], x["overtime"], x["overtime_pct"], x["rows"]) for x in stats["top_job_classes_by_overtime"][:6]])
print("top jobs OT share:", [(x["job_class"], x["overtime_pct"], x["rows"]) for x in stats["top_job_classes_by_overtime_share_min100rows"][:6]])
print("top units OT share:", [(x["unit"], x["overtime_pct"], x["rows"]) for x in stats["top_units_by_overtime_share_min100rows"][:6]])
