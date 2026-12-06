"""Figures 1 and 2 for the comment. Reads analysis/G3 and analysis/H1; writes SVG to figures/.
Figure 1: placebo flag rates at a 25% threshold, change rule vs. level rule, 14 partners.
Figure 2: China's 74 chapters, post-2018 gap shift vs. effective-duty change, OLS fit with 95% band."""
from pathlib import Path
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
A, OUT = ROOT / "analysis", ROOT / "figures"; OUT.mkdir(exist_ok=True)
BLUE, ORANGE, INK, MUTED, GRID = "#1757ac", "#f47230", "#1a1a1a", "#666666", "#e3e6ea"
plt.rcParams.update({"font.family": "Arial", "font.size": 8.5, "svg.fonttype": "none", "svg.hashsalt": "uscbp-2026-1058",
                     "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": INK,
                     "axes.spines.top": False, "axes.spines.right": False})

# Figure 1
g = pd.read_csv(A / "G3_per_partner_flag_rates_25pct.csv").sort_values("flag_change")
fig, ax = plt.subplots(figsize=(6.2, 3.9))
y = np.arange(len(g)); h = 0.38
ax.barh(y + h / 2, g.flag_change, h, color=BLUE, label="Change rule (gap vs. own 2015–17 baseline)", edgecolor="white", linewidth=0.8)
ax.barh(y - h / 2, g.flag_level, h, color=ORANGE, label="Level rule (raw gap)", edgecolor="white", linewidth=0.8)
ax.set_yticks(y, g.partner)
ax.tick_params(axis="y", length=0)
ax.set_xlabel("Share of post-2018 chapter-years flagged at a 25% threshold (%)")
ax.xaxis.grid(True, color=GRID, linewidth=0.6); ax.set_axisbelow(True); ax.spines["left"].set_visible(False)
ax.set_xlim(0, 55)
for _, r in g.iterrows():
    i = list(g.partner).index(r.partner)
    if r.partner in ("China", "Cambodia"):
        ax.text(r.flag_change + 0.8, i + h / 2, f"{r.flag_change:.1f}", va="center", fontsize=7.5, color=INK)
    if r.partner in ("China", "Germany", "Mexico"):
        ax.text(r.flag_level + 0.8, i - h / 2, f"{r.flag_level:.1f}", va="center", fontsize=7.5, color=INK)
ax.legend(loc="lower right", frameon=False, fontsize=7.8)
fig.tight_layout(); fig.savefig(OUT / "fig1_placebo_flag_rates.svg", metadata={"Date": None}); fig.savefig(OUT / "fig1_placebo_flag_rates.png", dpi=300)

# Figure 2
c = pd.read_csv(A / "H1_gap_shift_vs_duty_change.csv"); c = c[c.partner == "China"]
x, yv = c.d_rate.values, c["shift"].values
n = len(x); X = np.c_[np.ones(n), x]; b = np.linalg.lstsq(X, yv, rcond=None)[0]
res = yv - X @ b; s2 = res @ res / (n - 2); sxx = ((x - x.mean()) ** 2).sum(); se = np.sqrt(s2 / sxx)
xs = np.linspace(x.min(), x.max(), 200)
band = stats.t.ppf(0.975, n - 2) * np.sqrt(s2 * (1 / n + (xs - x.mean()) ** 2 / sxx))
fig, ax = plt.subplots(figsize=(6.2, 3.6))
ax.axhline(0, color=MUTED, linewidth=0.6)
ax.fill_between(xs, b[0] + b[1] * xs - band, b[0] + b[1] * xs + band, color=BLUE, alpha=0.13, linewidth=0, label="95% confidence band")
ax.plot(xs, b[0] + b[1] * xs, color=BLUE, linewidth=1.6, label="OLS fit")
ax.scatter(x, yv, s=22, color=BLUE, edgecolor="white", linewidth=0.8, zorder=3, label="HS chapter (China)")
ax.set_xlabel("Change in effective duty rate, 2019–24 vs. 2015–17 (percentage points)")
ax.set_ylabel("Change in gap vs. own 2015–17 baseline\n(log points)")
ax.yaxis.grid(True, color=GRID, linewidth=0.6); ax.set_axisbelow(True)
ax.text(0.99, 0.97, f"Slope {abs(b[1]):.3f} per point (SE {se:.3f}), n = {n}", transform=ax.transAxes,
        ha="right", va="top", fontsize=8, color=INK)
ax.legend(loc="lower right", frameon=False, fontsize=7.8)
fig.tight_layout(); fig.savefig(OUT / "fig2_china_dose_response.svg", metadata={"Date": None}); fig.savefig(OUT / "fig2_china_dose_response.png", dpi=300)
print(f"slope {b[1]:.5f} se {se:.5f} n {n}; x range {x.min():.1f}..{x.max():.1f}; y range {yv.min():.2f}..{yv.max():.2f}")
