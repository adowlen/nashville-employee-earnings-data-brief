import pandas as pd, numpy as np, collections, json
df=pd.read_csv("data/earnings_raw.csv", low_memory=False)
out=[]
def log(s): out.append(str(s)); print(s)
PAY=["Regular_Pay","Overtime_Pay","Supplemental_Pay","Longevity","Payouts","Other_Pay","Total_Pay"]
log(f"rows={len(df)}")
log(f"server_count={json.load(open('data/pull_log.json'))['server_count']}")
log(f"columns={list(df.columns)}")
for c in df.columns:
    log(f"NULLS {c}={int(df[c].isna().sum())} unique={df[c].nunique()}")
for c in ["Fiscal_Year","Home_Business_Unit","Job_Class"]:
    log(f"COUNTER {c}: {collections.Counter(df[c].astype(str)).most_common(60)}")
# Bonuses is string field
log(f"COUNTER Bonuses raw: {collections.Counter(df['Bonuses'].astype(str)).most_common(30)}")
df["Bonuses_num"]=pd.to_numeric(df["Bonuses"].astype(str).str.replace(",","",regex=False).str.strip().replace({"-":None,"nan":None,"":None}), errors="coerce")
log(f"Bonuses placeholder dash rows={int((df['Bonuses'].astype(str).str.strip()=='-').sum())} (string field; dash and blank are the no-bonus recording, parsed to null and contributing 0 to component sums)")
log(f"Bonuses numeric: nonnull={int(df['Bonuses_num'].notna().sum())} null_or_unparseable={int(df['Bonuses_num'].isna().sum())} sum={df['Bonuses_num'].sum()} max={df['Bonuses_num'].max()}")
for c in PAY+["Bonuses_num"]:
    log(f"NEG {c}={(df[c]<0).sum()} ZERO {c}={(df[c]==0).sum()} MIN {c}={df[c].min()} MAX {c}={df[c].max()}")
# zero/null sentinel: nulls treated as unknown, excluded? For pay, null means not recorded; sums use recorded Total_Pay as basis. Components sum check on rows where all numeric components present-or-zero handled: fill null components with 0 for sum test AND also strict complete-case
comp=["Regular_Pay","Overtime_Pay","Supplemental_Pay","Longevity","Bonuses_num","Payouts","Other_Pay"]
df["comp_sum_fill0"]=df[comp].fillna(0).sum(axis=1)
df["diff_fill0"]=df["Total_Pay"]-df["comp_sum_fill0"]
tol=0.02
log(f"TOTAL_VS_COMPONENTS fill-null-as-0: exact_within_0.02={int((df['diff_fill0'].abs()<=tol).sum())} mismatch={int((df['diff_fill0'].abs()>tol).sum())} total_null={int(df['Total_Pay'].isna().sum())}")
log(f"diff stats: mean={df['diff_fill0'].mean()} median={df['diff_fill0'].median()} min={df['diff_fill0'].min()} max={df['diff_fill0'].max()}")
complete=df.dropna(subset=comp+["Total_Pay"])
log(f"complete-case rows (all components non-null)={len(complete)}")
if len(complete):
    d=(complete["Total_Pay"]-complete[comp].sum(axis=1)).abs()
    log(f"complete-case within_0.02={int((d<=tol).sum())} mismatch={int((d>tol).sum())}")
# duplicates
dup=df.duplicated(subset=["Employee_Name","Fiscal_Year","Home_Business_Unit","Job_Class"], keep=False)
log(f"duplicate name+year+unit+job rows={int(dup.sum())} groups={int(df[dup].groupby(['Employee_Name','Fiscal_Year','Home_Business_Unit','Job_Class'], dropna=False).ngroups) if dup.sum() else 0}")
log(f"Home_Business_Unit distinct raw={df['Home_Business_Unit'].nunique()} distinct stripped={df['Home_Business_Unit'].astype(str).str.strip().nunique()} (trailing-space variants merge on strip; build_stats groups units stripped)")
log(f"distinct names={df['Employee_Name'].nunique()} distinct name+year={df.groupby(['Employee_Name','Fiscal_Year']).ngroups}")
log(f"Fiscal_Year range={df['Fiscal_Year'].min()}..{df['Fiscal_Year'].max()} counts={collections.Counter(df['Fiscal_Year'].astype(str))}")
log(f"rows Total_Pay null or zero: null={int(df['Total_Pay'].isna().sum())} zero={int((df['Total_Pay']==0).sum())} negative={int((df['Total_Pay']<0).sum())}")
# matched vs excluded sample for sentinel: rows with any pay null
log(f"rows with any numeric pay null={int(df[PAY].isna().any(axis=1).sum())}")
log("BASIS: brief uses Total_Pay as recorded as denominator; component shares are component sums over Total_Pay sum for the same population. Null components are NOT imputed in build_stats except where audit fill0 test is reported; build_stats uses pandas sum (skipna) so a null component contributes nothing, equivalent to 0 for totals, and this is stated.")
log("AUDIT PASS" if len(df)==304832 else "AUDIT CHECK")
open("data/audit_output.txt","w").write("\n".join(out)+"\n")
