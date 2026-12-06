"""Signal vs noise of mirror-gap flagging rules (ANPRM Q1, Q10, Q11, Q20-21).

Uses the cached Comtrade HS2 panel (see pull_comtrade.py). No ground truth on evasion exists, so the
test is ENRICHMENT: how much more often does a rule flag the treated partner (China, post-2018) than
comparison partners that were not subject to the 2018-19 US tariff action? A rule that flags China and
comparison partners at similar rates is mostly measuring structural noise.

  LEVEL rule:    flag if adjusted gap_t < -ln(1+T)         (US-recorded value below partner export value by > T)
  CHANGE rule:   flag if gap_t - baseline < -ln(1+T)        (baseline = the same partner-chapter's mean gap in 2015-17)
Adjusted gap = ln(M) - ln(X) - ln(1/(1-F)), F = freight share (default 4.5%).
Chapters need min(X, M) >= MIN_VALUE in the year (and in >=2 baseline years for the CHANGE rule).
Outputs analysis/G_*.csv.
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
F, MIN_VALUE = 0.045, 50e6
NAMES = {156: "China", 704: "Vietnam", 484: "Mexico", 764: "Thailand", 458: "Malaysia", 699: "India",
         410: "South Korea", 116: "Cambodia", 360: "Indonesia", 392: "Japan", 276: "Germany",
         124: "Canada", 608: "Philippines", 792: "Turkey"}
TREATED = "China"
EXCLUDE_ROBUST = {"Malaysia"}          # origin-vs-destination recording artifact; also run without it

rows = []
for f in glob.glob(str(ROOT / "data/comtrade/raw/*.json")):
    rep, par, yr, flow = os.path.basename(f)[:-5].split("_")
    for r in json.load(open(f, encoding="utf-8")).get("data", []):
        ch = r["cmdCode"]
        if ch.isdigit() and len(ch) == 2 and r["primaryValue"]:
            rows.append(dict(partner=NAMES[int(par) if flow == "M" else int(rep)], year=int(yr), flow=flow, ch=ch, v=r["primaryValue"]))
p = (pd.DataFrame(rows).pivot_table(index=["partner", "year", "ch"], columns="flow", values="v", aggfunc="sum")
     .reset_index().dropna(subset=["X", "M"]))
p = p[(p.X >= MIN_VALUE) & (p.M >= MIN_VALUE)].copy()
p["gap"] = np.log(p.M) - np.log(p.X) - math.log(1 / (1 - F))

# ---- G1. variance decomposition: how much of chapter-level gap variation is a persistent partner-chapter effect? ----
dec = []
for name, g in p.groupby("partner"):
    g = g[g.year <= 2017]                       # pre-tariff window only
    cnt = g.groupby("ch").gap.transform("count")
    g = g[cnt >= 2]
    if len(g) < 20:
        continue
    between = g.groupby("ch").gap.transform("mean")
    tot_var = g.gap.var()
    within = ((g.gap - between) ** 2).sum() / (len(g) - g.ch.nunique())
    dec.append(dict(partner=name, chapters=g.ch.nunique(), obs=len(g),
                    persistent_share_pct=100 * (1 - within / tot_var), total_sd_log=math.sqrt(tot_var),
                    transitory_sd_log=math.sqrt(within)))
pd.DataFrame(dec).to_csv(OUT / "G1_variance_decomposition_pre2018.csv", index=False)

# ---- G2. enrichment of LEVEL vs CHANGE rules, China (post-2018) vs comparison partners ----
base = (p[p.year <= 2017].groupby(["partner", "ch"]).gap.agg(["mean", "count"]).reset_index()
        .query("count >= 2").rename(columns={"mean": "base"}))
post = p[p.year >= 2019].merge(base[["partner", "ch", "base"]], on=["partner", "ch"], how="inner")
post["dev"] = post.gap - post.base
res = []
for T in (0.10, 0.25, 0.50):
    thr = -math.log(1 + T)
    for rule, col in (("LEVEL", "gap"), ("CHANGE_vs_own_baseline", "dev")):
        for robust in (False, True):
            ctrl = post[(post.partner != TREATED) & (~post.partner.isin(EXCLUDE_ROBUST) if robust else True)]
            tr = post[post.partner == TREATED]
            fl_t = (tr[col] < thr)
            fl_c = (ctrl[col] < thr)
            res.append(dict(threshold_pct=int(T * 100), rule=rule, controls_exclude_malaysia=robust,
                            china_flag_rate_pct=100 * fl_t.mean(),
                            control_flag_rate_pct=100 * fl_c.mean(),
                            enrichment_ratio=(fl_t.mean() / fl_c.mean()) if fl_c.mean() > 0 else np.nan,
                            china_value_flagged_pct=100 * tr.loc[fl_t, "M"].sum() / tr.M.sum(),
                            control_value_flagged_pct=100 * ctrl.loc[fl_c, "M"].sum() / ctrl.M.sum(),
                            n_china=len(tr), n_controls=len(ctrl)))
pd.DataFrame(res).to_csv(OUT / "G2_rule_enrichment.csv", index=False)

# ---- G3. per-partner flag rates under the CHANGE rule at 25% (who looks like China?) ----
thr = -math.log(1.25)
g3 = (post.assign(flag_level=post.gap < thr, flag_change=post.dev < thr)
      .groupby("partner")[["flag_level", "flag_change"]].mean().mul(100).round(1).reset_index())
g3.to_csv(OUT / "G3_per_partner_flag_rates_25pct.csv", index=False)

pd.set_option("display.width", 200)
print("G1 persistent share of pre-2018 chapter-gap variance (by partner):")
print(pd.DataFrame(dec).round(1).to_string(index=False))
print("\nG2 enrichment (China post-2018 flag rate / comparison flag rate):")
print(pd.DataFrame(res).round(2).to_string(index=False))
print("\nG3 per-partner flag rates at 25% (post-2018):")
print(g3.to_string(index=False))
