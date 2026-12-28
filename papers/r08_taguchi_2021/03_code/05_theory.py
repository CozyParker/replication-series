"""Theory test, exactly as fixed in 07_theory_plan.md. -> theory_tests.csv, theory_loo.csv"""
import numpy as np, pandas as pd
import config as c, models as m
x = pd.read_parquet(c.CLEAN / "analysis.parquet"); d = m.main_sample(x); rows = []
def prep(s):
    s = s[s.credit.notna() & (s.credit <= 300)].copy(); s["cr10"] = (s.credit - s.credit.mean()) / 10; s["mdb_cr10"] = s.mdb * s.cr10; return s.reset_index(drop=True)
P, A = prep(m.by_project(d)), prep(d); E = ("cr10", "mdb_cr10")
def add(t, lab, s, y, kind, v="mdb_cr10", **k):
    f = m.fit(s, y, kind, "cluster", **k); rows.append((t, lab, v, f.params[v], f.bse[v], f.pvalues[v], len(s), s.country.nunique())); return f
for lab, s in (("one row per project", P), ("all rows", A)):
    add("T1", lab, s, "inv", "ppml", extra=E); add("T2", lab, s, "inv", "ppml", extra=E, fe=("year", "country")); add("T3", lab, s, "ln_inv", "ols", extra=E)
    med = s.credit.median()
    for h, q in (("lower half of credit", s[s.credit <= med]), ("upper half of credit", s[s.credit > med])):
        add("T4", f"{lab}, {h}", q.reset_index(drop=True), "inv", "ppml", v="mdb"); add("T4 logs", f"{lab}, {h}", q.reset_index(drop=True), "ln_inv", "ols", v="mdb")
    add("T5", lab + ", without China", s[s.country != "China"].reset_index(drop=True), "inv", "ppml", extra=E)
R = pd.DataFrame(rows, columns=["test", "sample", "term", "coef", "se_country", "p", "N", "countries"]); R.to_csv(c.OUT / "theory_tests.csv", index=False); print(R.round(4).to_string(index=False)); print("median credit", P.credit.median(), "dropped credit>300", int((d.credit > 300).sum()))
L = []
for k in sorted(P.country.unique()):
    f = m.fit(P[P.country != k].reset_index(drop=True), "inv", "ppml", "cluster", extra=E); L.append((k, f.params["mdb_cr10"], f.pvalues["mdb_cr10"]))
L = pd.DataFrame(L, columns=["dropped", "coef", "p"]).sort_values("coef"); L.to_csv(c.OUT / "theory_loo.csv", index=False); print(pd.concat([L.head(3), L.tail(3)]).round(4).to_string(index=False))
