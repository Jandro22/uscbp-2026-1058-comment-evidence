"""Sensitivity of the sampling-design comparison (simulate_sampling.py) to prevalence and risk-score quality.
Same designs and estimators; 100 replications per setting. Output analysis/K3_simulation_sensitivity.csv. SYNTHETIC."""
import numpy as np, pandas as pd
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
rng = np.random.default_rng(20261207)
N, K, REPS, B, EPS, FLOOR = 400_000, 4_000, 100, 1.2, 0.20, 0.20
sig = lambda x: 1/(1+np.exp(-x))
def calib(z, prev):
    lo, hi = -14, 4
    for _ in range(60):
        mid=(lo+hi)/2
        lo,hi=(lo,mid) if sig(mid+B*z).mean()>prev else (mid,hi)
    return (lo+hi)/2
out=[]
for prev in (0.01,0.03,0.10):
    for noise in (0.5,1.0,2.0):
        acc={k:[] for k in ("g","r","m","f")}
        for _ in range(REPS):
            z=rng.standard_normal(N); y=rng.random(N)<sig(calib(z,prev)+B*z); s=z+noise*rng.standard_normal(N); T=y.mean()
            idx=np.argpartition(-s,K)[:K]; acc["g"].append((y[idx].sum(),y[idx].mean(),T))
            idx=rng.choice(N,K,replace=False); acc["r"].append((y[idx].sum(),y[idx].mean(),T))
            kr=int(EPS*K); kt=K-kr; top=np.argpartition(-s,kt)[:kt]; rest=np.setdiff1d(np.arange(N),top,assume_unique=True)
            rnd=rng.choice(rest,kr,replace=False); est=(y[top].sum()+y[rnd].sum()*len(rest)/kr)/N; acc["m"].append((y[top].sum()+y[rnd].sum(),est,T))
            rank=s.argsort().argsort()/(N-1); w=rank**3; pi=np.clip(FLOOR*K/N+(1-FLOOR)*K*w/w.sum(),0,1); sel=rng.random(N)<pi
            acc["f"].append((y[sel].sum(),(y[sel]/pi[sel]).sum()/N,T))
        row=dict(prevalence=prev,score_noise_sd=noise)
        for k,lab in (("g","risk_ranked"),("r","random"),("m","mixed"),("f","floor_ipw")):
            a=np.array(acc[k],float); found,est,T=a[:,0],a[:,1],a[:,2]
            row[f"{lab}_found"]=found.mean(); row[f"{lab}_bias_pct"]=100*(est.mean()-T.mean())/T.mean(); row[f"{lab}_rmse_pct"]=100*np.sqrt(((est-T)**2).mean())/T.mean()
        out.append(row)
d=pd.DataFrame(out); d.to_csv(ROOT/"analysis/K3_simulation_sensitivity.csv",index=False)
pd.set_option("display.width",250)
print(d[["prevalence","score_noise_sd","risk_ranked_found","risk_ranked_bias_pct","random_found","random_rmse_pct","mixed_found","mixed_rmse_pct","floor_ipw_found","floor_ipw_bias_pct","floor_ipw_rmse_pct"]].round(1).to_string(index=False))
