import csv, json, collections
rows=list(csv.DictReader(open("data/earnings_raw.csv")))
def num(v):
    if v is None: return None
    v=str(v).replace(",","").strip()
    if v in ("","-","nan"): return None
    try: return float(v)
    except: return None
usable=[r for r in rows if num(r["Total_Pay"]) is not None]
tot=sum(num(r["Total_Pay"]) for r in usable); reg=sum(num(r["Regular_Pay"]) or 0 for r in usable); ot=sum(num(r["Overtime_Pay"]) or 0 for r in usable)
fy25=[r for r in usable if r["Fiscal_Year"]=="2025"]; t25=sum(num(r["Total_Pay"]) for r in fy25); ot25=sum(num(r["Overtime_Pay"]) or 0 for r in fy25)
comp_mismatch=0
for r in usable:
    cs=sum(num(r[c]) or 0 for c in ["Regular_Pay","Overtime_Pay","Supplemental_Pay","Longevity","Bonuses","Payouts","Other_Pay"])
    if abs(cs-num(r["Total_Pay"]))>0.02: comp_mismatch+=1
units=collections.defaultdict(float)
for r in usable:
    u=(r["Home_Business_Unit"] or "").strip()
    if u: units[u]+= num(r["Overtime_Pay"]) or 0
top_unit=max(units.items(), key=lambda kv: kv[1])
checks={"rows":len(rows)==304832,"usable_rows":len(usable)==303254,"pooled_total":abs(tot-12487610257.45)<1.0,"pooled_regular_pct":abs(reg/tot*100-93.04)<0.01,"pooled_overtime_pct":abs(ot/tot*100-2.93)<0.01,"fy2025_overtime_pct":abs(ot25/t25*100-3.43)<0.01,"fy2025_total":abs(t25-1596821423.47)<1.0,"component_mismatch_rows":comp_mismatch==4,"top_unit_overtime":top_unit[0]=="FIR USD Fire Operations" and abs(top_unit[1]-30466243.71)<1.0,"null_total_all_2023":all(r["Fiscal_Year"]=="2023" for r in rows if num(r["Total_Pay"]) is None)}
out={"checks":checks,"PASS":all(checks.values()),"rows":len(rows),"usable":len(usable),"pooled_total":tot,"fy2025_overtime_pct":round(ot25/t25*100,2),"component_mismatch_rows":comp_mismatch,"top_unit":top_unit}
json.dump(out, open("data/verify_independent_output.json","w"), indent=1); print(out)
