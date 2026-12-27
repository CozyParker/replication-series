"""Chart for the post: 1080 x 1080 PNG, built from 04_outputs only."""
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import config as c
INK, MUTED, GRID, BG, BLUE, ORANGE = "#0b0b0b", "#5c5b57", "#e4e3df", "#fcfcfb", "#2a78d6", "#eb6834"
plt.rcParams["font.family"] = ["Liberation Sans", "DejaVu Sans"]
r = pd.read_csv(c.OUT / "robustness.csv"); r = r[r.variable == "TypePPP10"].set_index("check")
_, b, t, *_ = c.PAPER[c.HEADLINE]
rows = [("Published in the paper", "2,215 projects", b, b / t, ORANGE)]
for k, l in (("0 Headline", "Our rebuild"), ("2 Without Brazil", "Without Brazil"),
             ("8 Exploratory: without Brazil's BROT rows", "Without 130 Brazilian\nrehabilitation-contract rows"),
             ("8 Exploratory: one row per project name (investment summed)", "Repeated yearly rows\nmerged into one per project")):
    rows.append((l, f"{int(r.N[k]):,} projects" if k.startswith(("0", "2")) else f"{int(r.N[k]):,} rows", r.coef[k], r.se_country[k], BLUE))
f = plt.figure(figsize=(10.8, 10.8), dpi=100, facecolor=BG)
a = f.add_axes([.40, .20, .54, .54], facecolor=BG)
for i, (l, n, v, se, col) in enumerate(rows):
    y = -i
    a.plot([v - 1.96 * se, v + 1.96 * se], [y, y], color=col, lw=3, solid_capstyle="round", zorder=3)
    a.plot(v, y, "o", ms=15, color=col, mec=BG, mew=2, zorder=4)
    a.text(v, y + .2, f"{v:.3f}", ha="center", va="bottom", fontsize=18, color=INK, fontweight="bold", zorder=5,
           bbox=dict(facecolor=BG, edgecolor="none", pad=2))

    a.text(-.63, y + .02, l, transform=a.get_yaxis_transform(), ha="left", va="bottom", fontsize=17, color=INK, linespacing=1.15)
    a.text(-.63, y - .06, n, transform=a.get_yaxis_transform(), ha="left", va="top", fontsize=14, color=MUTED)
a.axvline(0, color=INK, lw=1.2, zorder=2)
a.set_ylim(-len(rows) + .45, .6); a.set_xlim(-.16, .72); a.set_yticks([]); a.set_xticks([0, .2, .4, .6])
a.tick_params(axis="x", length=0, labelsize=15, labelcolor=MUTED, pad=8); a.grid(axis="x", color=GRID, lw=1, zorder=0)
for s in a.spines.values(): s.set_visible(False)
f.text(.06, .945, "The published result is rebuilt exactly,\nbut it depends on Brazil", fontsize=31, fontweight="bold", color=INK, va="top", linespacing=1.15)
f.text(.06, .835, "Change in log private investment for one step up the paper's 10-step\ncontract-risk scale. Renewable energy projects, 1997 to 2019.", fontsize=17, color=MUTED, va="top", linespacing=1.3)
f.text(.06, .115, "Dots are estimates; lines are 95% confidence intervals, clustered by country. A line that crosses zero\nmeans no reliable link. The last two rows are checks added after seeing the Brazil result.\nPaper: Fleta-Asín and Muñoz (2024), Journal of Environmental Management 357, 120650.\nData: World Bank project database, authors' public version (Zenodo 14786273).", fontsize=13.5, color=MUTED, va="top", linespacing=1.4)
f.savefig(c.OUT / "post_chart.png", facecolor=BG); print("saved")
