"""Robustness grid for analyze_signal.py G2: freight share F, minimum chapter value, baseline window."""
import glob, json, math, os
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parent.parent
NAMES = {156:"China",704:"Vietnam",484:"Mexico",764:"Thailand",458:"Malaysia",699:"India",410:"South Korea",116:"Cambodia",360:"Indonesia",392:"Japan",276:"Germany",124:"Canada",608:"Philippines",792:"Turkey"}
rows=[]
for f in glob.glob(str(ROOT/"data/comtrade/raw/*.json")):
    rep,par,yr,flow=os.path.basename(f)[:-5].split("_")
    for r in json.load(open(f,encoding="utf-8")).get("data",[]):
        if r["cmdCode"].isdigit() and len(r["cmdCode"])==2 and r["primaryValue"]:
            rows.append(dict(partner=NAMES[int(par) if flow=="M" else int(rep)],year=int(yr),flow=flow,ch=r["cmdCode"],v=r["primaryValue"]))
raw=pd.DataFrame(rows).pivot_table(index=["partner","year","ch"],columns="flow",values="v",aggfunc="sum").reset_index().dropna(subset=["X","M"])
out=[]
T=0.25; thr=-math.log(1+T)
for F in (0.0,0.02,0.045,0.08):
  for MINV in (10e6,50e6,150e6):
    for base_end in (2016,2017):
      p=raw[(raw.X>=MINV)&(raw.M>=MINV)].copy()
      p["gap"]=np.log(p.M)-np.log(p.X)-math.log(1/(1-F))
      b=p[p.year<=base_end].groupby(["partner","ch"]).gap.agg(["mean","count"]).reset_index().query("count>=2").rename(columns={"mean":"base"})
      post=p[p.year>=2019].merge(b[["partner","ch","base"]],on=["partner","ch"]); post["dev"]=post.gap-post.base
      ctrl=post[(post.partner!="China")&(post.partner!="Malaysia")]; tr=post[post.partner=="China"]
      row=dict(F=F,min_value_musd=MINV/1e6,baseline_end=base_end,n_china=len(tr),n_ctrl=len(ctrl))
      for rule,col in (("level","gap"),("change","dev")):
          a=(tr[col]<thr).mean(); c=(ctrl[col]<thr).mean(); row[f"{rule}_china_pct"]=100*a; row[f"{rule}_ctrl_pct"]=100*c; row[f"{rule}_enrich"]=a/c if c>0 else np.nan
      out.append(row)
d=pd.DataFrame(out); d.to_csv(ROOT/"analysis"/"G4_robustness_grid.csv",index=False)
pd.set_option("display.width",220)
print(d.round(2).to_string(index=False))
print("\nchange-rule enrichment range:",round(d.change_enrich.min(),2),"-",round(d.change_enrich.max(),2),"| level-rule range:",round(d.level_enrich.min(),2),"-",round(d.level_enrich.max(),2))
print("share of cells where change > level enrichment:",round((d.change_enrich>d.level_enrich).mean()*100),"%")
