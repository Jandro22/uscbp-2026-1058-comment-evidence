"""Extra robustness checks used in the comment (outputs analysis/K_*.csv).
K1 out-of-sample persistence: does a partner-chapter's 2015-17 mean gap predict its 2019-24 mean gap? (comparison partners)
K2 dose-response variants for China: value-weighted; 2025 alone; duty level instead of change.
"""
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
p=p[(p.X>=MIN_VALUE)&(p.M>=MIN_VALUE)].copy(); p["gap"]=np.log(p.M)-np.log(p.X)-math.log(1/(1-F))
b=p[p.year<=2017].groupby(["partner","ch"]).gap.agg(["mean","count"]).reset_index().query("count>=2").rename(columns={"mean":"base"})
a=p[p.year.between(2019,2024)].groupby(["partner","ch"]).agg(post=("gap","mean"),val=("M","mean")).reset_index()
m=b.merge(a,on=["partner","ch"])
k1=[]
for name,g in [("All comparison partners",m[m.partner!="China"]),("Comparison excl. Malaysia",m[~m.partner.isin(["China","Malaysia"])]),("China",m[m.partner=="China"])]:
    X=np.c_[np.ones(len(g)),g.base]; beta=np.linalg.lstsq(X,g.post,rcond=None)[0]
    k1.append(dict(sample=name,n=len(g),corr=np.corrcoef(g.base,g.post)[0,1],slope=beta[1],intercept=beta[0]))
pd.DataFrame(k1).to_csv(OUT/"K1_out_of_sample_persistence.csv",index=False)
# within-partner version: demean by partner to remove country-level offsets
w=m[m.partner!="China"].copy(); w["b_d"]=w.base-w.groupby("partner").base.transform("mean"); w["p_d"]=w.post-w.groupby("partner").post.transform("mean")
k1w=np.corrcoef(w.b_d,w.p_d)[0,1]
# K2 dose variants (China)
d=pd.read_csv(ROOT/"data/census/duties_hs2.csv",dtype={"ch":str}); d=d[d.ch.str.len()<=2].copy(); d["ch"]=d.ch.str.zfill(2)
d=d[d.partner=="China"]; d["conval"]=pd.to_numeric(d.conval); d["duty"]=pd.to_numeric(d.duty)
def rate(y0,y1):
    g=d[d.year.between(y0,y1)].groupby("ch")[["conval","duty"]].sum(); return 100*g.duty/g.conval
r_pre, r_post, r25 = rate(2015,2017), rate(2019,2024), rate(2025,2025)
c=m[m.partner=="China"].set_index("ch")
g25=p[(p.partner=="China")&(p.year==2025)].set_index("ch").gap
def wls(x,y,wt=None):
    x,y=np.asarray(x,float),np.asarray(y,float); wt=np.ones(len(x)) if wt is None else np.asarray(wt,float)
    W=np.sqrt(wt); X=np.c_[np.ones(len(x)),x]; beta=np.linalg.lstsq(X*W[:,None],y*W,rcond=None)[0]
    r=(y-X@beta); n=len(y); s2=(wt*r**2).sum()/(n-2); xm=(wt*x).sum()/wt.sum()
    se=math.sqrt(s2/((wt*(x-xm)**2).sum())); return beta[1],se,n
res=[]
j=c.join((r_post-r_pre).rename("dd"),how="inner").dropna()
s,se,n=wls(j.dd,j.post-j.base); res.append(dict(spec="Unweighted, 2019-24 shift vs duty change (main)",slope=s,se=se,n=n))
s,se,n=wls(j.dd,j.post-j.base,j.val); res.append(dict(spec="Weighted by import value",slope=s,se=se,n=n))
s,se,n=wls(r_post.reindex(j.index),j.post-j.base); res.append(dict(spec="2019-24 duty level instead of change",slope=s,se=se,n=n))
j25=c[["base"]].join(g25.rename("g25"),how="inner").join((r25-r_pre).rename("dd25"),how="inner").dropna()
s,se,n=wls(j25.dd25,j25.g25-j25.base); res.append(dict(spec="2025 alone: 2025 shift vs 2025 duty change",slope=s,se=se,n=n))
k2=pd.DataFrame(res); k2.to_csv(OUT/"K2_dose_response_variants.csv",index=False)
pd.set_option("display.width",200)
print(pd.DataFrame(k1).round(3).to_string(index=False)); print("within-partner demeaned corr (comparison):",round(k1w,3))
print(k2.round(4).to_string(index=False))
print("China 2025: mean duty change pp",round(j25.dd25.mean(),1),"mean shift",round((j25.g25-j25.base).mean(),3))
