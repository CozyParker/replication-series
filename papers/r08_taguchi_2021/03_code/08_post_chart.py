"""Chart for the post: 1080 x 1080 PNG, built from 04_outputs only."""
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import config as c
INK, MUTED, GRID, BLUE, GREEN = "#10233f", "#55627a", "#dfe6f0", "#1d5fb3", "#1a9e5c"
plt.rcParams["font.family"] = ["Liberation Sans", "DejaVu Sans"]
r = pd.read_csv(c.OUT / "site_estimates.csv").set_index("check"); b, t = c.PAPER_PPML["mdb"]
rows = [("Published in the paper", f"{c.PAPER_N:,} project records", b, b / t, GREEN)] + [(l, f"{int(r.N[k]):,} project records", r.coef[k], r.se_country[k], BLUE) for k, l in (
    ("On logs", "Ours, size in logs"), ("Headline", "Ours, size in dollars"), ("One row per project", "In dollars, each\nproject counted once"), ("Country averages removed", "In dollars, country\naverages removed"))]
f = plt.figure(figsize=(10.8, 10.8), dpi=100, facecolor="white"); a = f.add_axes([.38, .2, .56, .545])
for i, (l, n, v, se, col) in enumerate(rows):
    y = -i
    a.plot([v - 1.96 * se, v + 1.96 * se], [y, y], color=col, lw=4, solid_capstyle="round", zorder=3); a.plot(v, y, "o", ms=17, color=col, mec="white", mew=2, zorder=4)
    a.text(v, y + .2, f"{v:.3f}", ha="center", va="bottom", fontsize=20, color=INK, fontweight="bold", zorder=5)
    a.text(-.56, y + .02, l, transform=a.get_yaxis_transform(), ha="left", va="bottom", fontsize=19, color=INK, linespacing=1.12)
    a.text(-.56, y - .06, n, transform=a.get_yaxis_transform(), ha="left", va="top", fontsize=15, color=MUTED)
a.axvline(0, color=INK, lw=1.4, zorder=2); a.set_ylim(-len(rows) + .5, .6); a.set_xlim(-.1, .53); a.set_yticks([]); a.set_xticks([0, .2, .4])
a.tick_params(axis="x", length=0, labelsize=16, labelcolor=MUTED, pad=8); a.grid(axis="x", color=GRID, lw=1.2, zorder=0)
for s in a.spines.values(): s.set_visible(False)
f.text(.06, .95, "Bank-backed projects are larger.\nHow much depends on the scale", fontsize=34, fontweight="bold", color=INK, va="top", linespacing=1.15)
f.text(.06, .835, "Development bank support and the size of infrastructure projects.\nPoisson model, 120 developing countries, 1997 to 2020.", fontsize=18, color=MUTED, va="top", linespacing=1.3)
f.text(.06, .145, "Dots are estimates; lines are 95% confidence intervals, clustered by country. A line that crosses zero means\nnot significant at the 5% level. The paper's interval is worked out from its t-statistic. In dollars, 0.212 means\nabout 24% larger. The log version cannot be read as a percentage.\nPaper: Taguchi and Yasumura (2021), Sustainability 13(15), 8412, CC BY 4.0.\nData: Fernández-Olmos et al. (2025), Zenodo 14786273, CC BY 4.0; International Monetary Fund, World\nEconomic Outlook, April 2021.", fontsize=13.5, color=MUTED, va="top", linespacing=1.35)
f.savefig(c.OUT / "post_chart.png", facecolor="white"); print("saved")
