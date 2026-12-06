"""Monte-Carlo comparison of document-request designs (ANPRM Q3 / Q20). SYNTHETIC DATA: this
illustrates statistical properties of designs; it is not an empirical estimate of customs fraud.

Population: N entries. Each has a latent risk z ~ N(0,1). True violation probability
p_i = sigmoid(a + b*z_i), a chosen so overall prevalence ~ PREV. CBP's risk score is imperfect:
s_i = z_i + noise (corr set by NOISE). Budget: K document requests.

Designs
  greedy      top-K by score (pure risk-based targeting)
  random      simple random sample of K
  mixed       fraction EPS of K drawn uniformly at random, the rest top-ranked by score
  floor_ipw   Poisson sampling, inclusion prob proportional to a smooth increasing function of the
              score with a minimum floor in every entry; Horvitz-Thompson (inverse-probability) weights
Estimators: naive = violation rate among requested entries; HT = sum(y/pi)/N (unbiased when pi>0 for all).
Outputs analysis/F_sampling_simulation.csv and prints a table.
"""
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
rng = np.random.default_rng(20261206)
N, K, REPS = 400_000, 4_000, 300      # K/N = 1% of entries requested (scale-free illustration)
PREV, B, NOISE = 0.03, 1.2, 1.0       # prevalence, risk gradient, score noise sd
EPS, FLOOR_SHARE = 0.20, 0.20         # share of requests drawn at random / share of budget spent on floor


def sigmoid(x):
    return 1 / (1 + np.exp(-x))


def calibrate_a(z):
    lo, hi = -12, 2
    for _ in range(60):
        mid = (lo + hi) / 2
        if sigmoid(mid + B * z).mean() > PREV:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


res = {k: [] for k in ["greedy", "random", "mixed", "floor_ipw"]}
for r in range(REPS):
    z = rng.standard_normal(N)
    a = calibrate_a(z)
    p = sigmoid(a + B * z)
    y = rng.random(N) < p
    s = z + NOISE * rng.standard_normal(N)
    true = y.mean()
    low = s < np.median(s)                # bottom half by score: the region targeting never looks at
    true_low = y[low].mean()

    # greedy
    idx = np.argpartition(-s, K)[:K]
    res["greedy"].append(dict(found=y[idx].sum(), est_naive=y[idx].mean(), est_ht=np.nan, true=true,
                              est_low=np.nan, true_low=true_low))
    # random
    idx = rng.choice(N, K, replace=False)
    res["random"].append(dict(found=y[idx].sum(), est_naive=y[idx].mean(), est_ht=y[idx].mean(), true=true,
                              est_low=y[idx][low[idx]].mean() if low[idx].any() else np.nan, true_low=true_low))
    # mixed: EPS*K uniform random + (1-EPS)*K top-scored among the rest; HT with pi = EPS*K/N + (1-EPS)*[top set]
    kr = int(EPS * K)
    kt = K - kr
    top = np.argpartition(-s, kt)[:kt]
    pi = np.full(N, kr / N)
    pi[top] = 1.0                          # top set always requested (certain inclusion)
    rest = np.setdiff1d(np.arange(N), top, assume_unique=True)
    rnd = rng.choice(rest, kr, replace=False)
    pi[rest] = kr / len(rest)
    sel = np.concatenate([top, rnd])
    res["mixed"].append(dict(found=y[sel].sum(), est_naive=y[sel].mean(), est_ht=(y[sel] / pi[sel]).sum() / N,
                             true=true,
                             est_low=(y[rnd][low[rnd]].mean() if low[rnd].any() else np.nan), true_low=true_low))
    # floor design: pi_i = floor + c * rank-based weight; Poisson sampling
    rank = s.argsort().argsort() / (N - 1)         # 0..1
    w = rank ** 3
    pi = np.full(N, FLOOR_SHARE * K / N) + (1 - FLOOR_SHARE) * K * w / w.sum()
    pi = np.clip(pi, 0, 1)
    sel = rng.random(N) < pi
    res["floor_ipw"].append(dict(found=y[sel].sum(), est_naive=y[sel].mean(),
                                 est_ht=(y[sel] / pi[sel]).sum() / N, true=true,
                                 est_low=((y[sel & low] / pi[sel & low]).sum() / low.sum()) if (sel & low).any() else np.nan,
                                 true_low=true_low))

rows = []
for k, v in res.items():
    d = pd.DataFrame(v)
    est = d.est_ht if k in ("random", "mixed", "floor_ipw") else d.est_naive
    rows.append(dict(design=k,
                     violations_found_mean=d.found.mean(),
                     overall_prev_true=d.true.mean(),
                     overall_est_mean=est.mean(),
                     overall_bias_pct_of_true=100 * (est.mean() - d.true.mean()) / d.true.mean(),
                     overall_rmse_pct_of_true=100 * np.sqrt(((est - d.true) ** 2).mean()) / d.true.mean(),
                     lowrisk_prev_true=d.true_low.mean(),
                     lowrisk_est_mean=d.est_low.mean(),
                     lowrisk_est_available_pct=100 * d.est_low.notna().mean()))
out = pd.DataFrame(rows)
(ROOT / "analysis").mkdir(exist_ok=True)
out.to_csv(ROOT / "analysis" / "F_sampling_simulation.csv", index=False)
pd.set_option("display.width", 200)
print(f"N={N:,} K={K:,} ({100*K/N:.1f}%) reps={REPS} prevalence~{PREV:.0%} score noise sd={NOISE}")
print(out.round(3).to_string(index=False))
