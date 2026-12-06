"""Mirror-trade analysis: partner-reported exports to the US vs US-reported imports (HS2 chapters).

Reads data/comtrade/raw/*.json (cached by pull_comtrade.py). Writes tables to analysis/.
Definitions
  X  = partner-reported exports to the US (Comtrade primaryValue, FOB-type)
  M  = US-reported imports from partner (Comtrade primaryValue, CIF)
  raw gap  g = ln(M) - ln(X)
  adj gap  = ln(M) - ln(X) - ln(1/(1-F)),  F = assumed freight+insurance share of CIF (default 4.5%)
Chapters enter chapter-level statistics only if min(X, M) >= MIN_VALUE in that partner-year.
"""
import glob
import json
import math
import os
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "analysis"
OUT.mkdir(exist_ok=True)
F = 0.045            # assumed CIF/FOB freight+insurance share (sensitivity run below)
MIN_VALUE = 50e6     # USD, per chapter-partner-year, both series
NAMES = {156: "China", 704: "Vietnam", 484: "Mexico", 764: "Thailand", 458: "Malaysia",
         699: "India", 410: "South Korea", 116: "Cambodia", 360: "Indonesia", 392: "Japan",
         276: "Germany", 124: "Canada", 608: "Philippines", 792: "Turkey"}

rows = []
for f in glob.glob(str(ROOT / "data/comtrade/raw/*.json")):
    rep, par, yr, flow = os.path.basename(f)[:-5].split("_")
    d = json.load(open(f, encoding="utf-8"))
    for r in d.get("data", []):
        ch = r["cmdCode"]
        if not ch.isdigit() or len(ch) != 2 or r["primaryValue"] in (None, 0):
            continue
        partner = int(par) if flow == "M" else int(rep)  # the non-US country
        rows.append(dict(partner=partner, year=int(yr), flow=flow, ch=ch, v=r["primaryValue"]))
df = pd.DataFrame(rows)
piv = df.pivot_table(index=["partner", "year", "ch"], columns="flow", values="v", aggfunc="sum").reset_index()
piv = piv.dropna(subset=["X", "M"])
piv["name"] = piv.partner.map(NAMES)


def adj(gap_ln, f=F):
    return gap_ln - math.log(1 / (1 - f))


piv["gap"] = np.log(piv.M) - np.log(piv.X)
piv["gap_adj"] = piv.gap.apply(adj)

# ---- A. aggregate gap by partner-year (all chapters with both series) ----
tot = df.pivot_table(index=["partner", "year"], columns="flow", values="v", aggfunc="sum").reset_index().dropna()
tot["name"] = tot.partner.map(NAMES)
tot["raw_gap_pct"] = (tot.M / tot.X - 1) * 100
tot["adj_gap_pct"] = (tot.M * (1 - F) / tot.X - 1) * 100
tot.sort_values(["name", "year"]).to_csv(OUT / "A_aggregate_gap_by_partner_year.csv", index=False)

# ---- B. chapter-level dispersion and persistence ----
big = piv[(piv.X >= MIN_VALUE) & (piv.M >= MIN_VALUE)].copy()
disp_rows = []
for (name, year), g in big.groupby(["name", "year"]):
    pt = tot[(tot.name == name) & (tot.year == year)]
    disp_rows.append({
        "name": name, "year": year, "n_chapters": len(g),
        "trade_share_covered_pct": 100 * g.M.sum() / pt.M.sum() if len(pt) else np.nan,
        "median_adj_gap_pct": 100 * (math.exp(np.median(g.gap_adj)) - 1),
        "iqr_log_gap": np.subtract(*np.percentile(g.gap_adj, [75, 25])),
        "share_chapters_abs_gap_gt25pct": 100 * np.mean(np.abs(g.gap_adj) > math.log(1.25)),
        "share_chapters_abs_gap_gt50pct": 100 * np.mean(np.abs(g.gap_adj) > math.log(1.5)),
    })
disp = pd.DataFrame(disp_rows)
disp.to_csv(OUT / "B_chapter_dispersion.csv", index=False)

# persistence: correlation of chapter log gap in year t and t+1, within partner
pers = []
for (name), g in big.groupby("name"):
    wide = g.pivot(index="ch", columns="year", values="gap_adj")
    for y in wide.columns:
        if y + 1 in wide.columns:
            pair = wide[[y, y + 1]].dropna()
            if len(pair) >= 10:
                pers.append(dict(name=name, year=y, n=len(pair), corr=pair.corr().iloc[0, 1]))
pd.DataFrame(pers).to_csv(OUT / "B_persistence.csv", index=False)

# ---- C. false-positive simulation for a naive one-sided rule ----
# Rule: flag a chapter-partner-year if US-recorded value is below partner export value by more than T
# (i.e. adjusted gap < -ln(1+T)). Report the share of chapter-years and of trade value flagged, by partner.
fp = []
for T in (0.10, 0.25, 0.50):
    big["flag"] = big.gap_adj < -math.log(1 + T)
    for name, g in big.groupby("name"):
        fp.append(dict(threshold_pct=int(T * 100), name=name, n=len(g),
                       share_chapter_years_flagged=100 * g.flag.mean(),
                       share_trade_value_flagged=100 * g.loc[g.flag, "M"].sum() / g.M.sum()))
pd.DataFrame(fp).to_csv(OUT / "C_naive_rule_flag_rates.csv", index=False)

# ---- D. where did the China gap shift come from? (2015-17 vs 2023-25 average, chapter contributions) ----
if (piv.partner == 156).any():
    cn = piv[piv.partner == 156]
    pre = cn[cn.year.between(2015, 2017)].groupby("ch")[["X", "M"]].mean()
    post = cn[cn.year.between(2023, 2025)].groupby("ch")[["X", "M"]].mean()
    j = pre.join(post, lsuffix="_pre", rsuffix="_post").dropna()
    j["gap_pre"] = j.M_pre * (1 - F) - j.X_pre
    j["gap_post"] = j.M_post * (1 - F) - j.X_post
    j["shift_usd_bn"] = (j.gap_post - j.gap_pre) / 1e9
    j = j.sort_values("shift_usd_bn")
    j.to_csv(OUT / "D_china_gap_shift_by_chapter.csv")

# ---- E. sensitivity of aggregate adjusted gap to the assumed freight share ----
sens = []
for f in (0.02, 0.045, 0.08):
    t = tot.copy()
    t["adj_gap_pct"] = (t.M * (1 - f) / t.X - 1) * 100
    t["F"] = f
    sens.append(t[["name", "year", "F", "adj_gap_pct"]])
pd.concat(sens).to_csv(OUT / "E_freight_sensitivity.csv", index=False)

print("partners:", sorted(piv.name.unique()))
print(tot.sort_values(["name", "year"]).round(1).to_string(index=False))
