"""Dose-response: does China's mirror-gap shift (post-2018 vs own 2015-17 baseline) rise with the chapter's tariff increase?
Tariff exposure = change in Census effective duty rate (calculated duties / customs value), chapter-level, China 2019-24 mean minus 2015-17 mean.
Control: same regression for comparison partners (pooled, where duty change is small/other). Outputs analysis/H_*.csv."""
import glob, json, math, os
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parent.parent; OUT = ROOT / "analysis"
F, MIN_VALUE = 0.045, 50e6
NAMES = {156:"China",704:"Vietnam",484:"Mexico",764:"Thailand",458:"Malaysia",699:"India",410:"South Korea",116:"Cambodia",
         360:"Indonesia",392:"Japan",276:"Germany",124:"Canada",608:"Philippines",792:"Turkey"}
rows=[]
for f in glob.glob(str(ROOT/"data/comtrade/raw/*.json")):
    rep,par,yr,flow=os.path.basename(f)[:-5].split("_")
    for r in json.load(open(f,encoding="utf-8")).get("data",[]):
        ch=r["cmdCode"]
        if ch.isdigit() and len(ch)==2 and r["primaryValue"]:
            rows.append(dict(partner=NAMES[int(par) if flow=="M" else int(rep)],year=int(yr),flow=flow,ch=ch,v=r["primaryValue"]))
p=pd.DataFrame(rows).pivot_table(index=["partner","year","ch"],columns="flow",values="v",aggfunc="sum").reset_index().dropna(subset=["X","M"])
p=p[(p.X>=MIN_VALUE)&(p.M>=MIN_VALUE)].copy()
p["gap"]=np.log(p.M)-np.log(p.X)-math.log(1/(1-F))
d=pd.read_csv(ROOT/"data/census/duties_hs2.csv",dtype={"ch":str}); d=d[d.ch.str.len()<=2].copy(); d["ch"]=d.ch.str.zfill(2)
d["val"]=pd.to_numeric(d.conval); d["duty"]=pd.to_numeric(d.duty)
pre=d[d.year.between(2015,2017)].groupby(["partner","ch"])[["val","duty"]].sum(); post=d[d.year.between(2019,2024)].groupby(["partner","ch"])[["val","duty"]].sum()
dd=pd.DataFrame({"rate_pre":100*pre.duty/pre.val,"rate_post":100*post.duty/post.val}).dropna(); dd["d_rate"]=dd.rate_post-dd.rate_pre; dd=dd.reset_index()
b=p[p.year<=2017].groupby(["partner","ch"]).gap.agg(["mean","count"]).reset_index().query("count>=2").rename(columns={"mean":"base"})
a=p[p.year.between(2019,2024)].groupby(["partner","ch"]).gap.mean().reset_index().rename(columns={"gap":"post"})
m=b.merge(a,on=["partner","ch"]).merge(dd,on=["partner","ch"]); m["shift"]=m.post-m.base
m.to_csv(OUT/"H1_gap_shift_vs_duty_change.csv",index=False)
def ols(x,y):
    X=np.c_[np.ones(len(x)),x]; bta=np.linalg.lstsq(X,y,rcond=None)[0]; r=y-X@bta
    se=math.sqrt((r@r)/(len(y)-2)/((x-x.mean())@(x-x.mean()))); return bta[1],se,np.corrcoef(x,y)[0,1],len(y)
res=[]
for name,g in [("China",m[m.partner=="China"]),("Comparison (all non-China)",m[m.partner!="China"]),("Comparison excl. Malaysia",m[~m.partner.isin(["China","Malaysia"])])]:
    s,se,r,n=ols(g.d_rate.values,g["shift"].values)
    res.append(dict(sample=name,n_chapters=n,slope_log_gap_per_pp_duty=s,se=se,corr=r,mean_dduty_pp=g.d_rate.mean(),mean_shift=g["shift"].mean()))
# China: binned by tariff increase
c=m[m.partner=="China"].copy(); c["bin"]=pd.cut(c.d_rate,[-100,2,6,12,100],labels=["<=2pp","2-6pp","6-12pp",">12pp"])
bins=c.groupby("bin",observed=True).agg(n=("shift","size"),mean_dduty=("d_rate","mean"),mean_shift=("shift","mean"),median_shift=("shift","median")).reset_index()
pd.DataFrame(res).to_csv(OUT/"H2_dose_response_regression.csv",index=False); bins.to_csv(OUT/"H3_china_shift_by_duty_bin.csv",index=False)
pd.set_option("display.width",200); print(pd.DataFrame(res).round(3).to_string(index=False)); print(bins.round(3).to_string(index=False))
