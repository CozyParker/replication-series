"""Fit the models. Usage: 05_estimate.py headline | all. Needs the sample check to have passed."""
import sys
import pandas as pd
import config as c
from models import design, run
assert (c.OUT / "table2_check.csv").exists(), "run 04_check_sample.py first"
x = pd.read_parquet(c.CLEAN / "analysis.parquet")
which = [c.HEADLINE] if sys.argv[1:] == ["headline"] else [*c.MODELS, *c.INTERACT]
tabs, stats = [], []
for m in which:
    t, r = run(x, design(x, m), joint=len(which) > 1)
    tabs.append(t.assign(model=m)); stats.append((m, r["N"], r["G"], r["ll"], r["lr"], r["wald"], r.get("wald_joint"), r["s2_u"], r["s2_e"]))
name = "headline" if len(which) == 1 else "estimates"
T = pd.concat(tabs); T.to_csv(c.OUT / f"{name}.csv", index=False)
S = pd.DataFrame(stats, columns=["model", "N", "countries", "loglik", "lr_test", "wald_chi2", "wald_joint", "var_country", "var_project"])
S.to_csv(c.OUT / f"{name}_fit.csv", index=False)
print((T if len(which) == 1 else T[T.variable.str.startswith(("TypePPP", "Inter"))]).round(4).to_string(index=False)); print(S.round(4).to_string(index=False))
