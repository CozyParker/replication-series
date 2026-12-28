"""Which scale fits the published table? Table 7, column (e), on logs and on dollars, and a second sample rule. Added after the audit, 2026-12-28.
-> log_check.csv, sample_alternative.csv"""
import pandas as pd, statsmodels.api as sm
import config as c, models as m
x = pd.read_parquet(c.CLEAN / "analysis.parquet"); d = m.main_sample(x)
# Taguchi and Yasumura (2021), Table 7, column (e): coefficient, t
PAPER = {"support x energy": (.139, 7.375), "support x transport": (.095, 2.623), "support x other": (.332, 6.778), "energy": (.731, 6.821), "transport": (.872, 8.117), "other": (.538, 5.007), "ln_ypc": (.072, 8.128)}
X = d[c.CONTROLS].copy(); s = d.sector.astype(str).map({"Energy": "energy", "Transport": "transport"}).fillna("other")
for k in ("energy", "transport", "other"): X[k] = (s == k).astype(float); X["support x " + k] = X[k] * d.mdb
X = X.join(pd.get_dummies(d.year.astype(str), drop_first=True, dtype=float))
f = {n: sm.GLM(d[y], X, family=sm.families.Poisson()).fit(tol=1e-10) for n, y in (("logs", "ln_inv"), ("dollars", "inv"))}
r = pd.DataFrame([(k, *p, f["logs"].params[k], f["logs"].tvalues[k], f["dollars"].params[k]) for k, p in PAPER.items()], columns=["term", "paper_coef", "paper_t", "ours_logs", "t_plain_logs", "ours_dollars"])
r.to_csv(c.OUT / "log_check.csv", index=False); print(r.round(3).to_string(index=False))
a = x[x.complete95 & (x.inv >= c.MIN_INVESTMENT) & (x.blank == 0)].reset_index(drop=True); rows = []
for n, kind, y in (("OLS on logs", "ols", "ln_inv"), ("PPML on logs", "ppml", "ln_inv"), ("PPML on dollars", "ppml", "inv")):
    g = m.fit(a, y, kind, "cluster"); rows.append(("1996 kept, blank support dropped", n, g.params["mdb"], g.pvalues["mdb"], len(a), 100 * (len(a) / c.PAPER_N - 1)))
a = pd.DataFrame(rows, columns=["sample", "model", "coef", "p_country", "N", "gap_percent"]); a.to_csv(c.OUT / "sample_alternative.csv", index=False); print(a.round(3).to_string(index=False))
