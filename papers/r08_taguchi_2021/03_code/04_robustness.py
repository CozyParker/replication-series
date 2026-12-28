"""Stress tests listed in 01_identification.md. -> robustness.csv, leave_one_country_out.csv, repeated_projects.csv"""
import numpy as np, pandas as pd
import config as c, models as m
x = pd.read_parquet(c.CLEAN / "analysis.parquet"); d = m.main_sample(x); d[["country", "year", "inv", "ln_inv", "mdb"] + c.CONTROLS].to_csv(c.CLEAN / "for_r.csv", index=False)
p1, ps = m.by_project(d), m.by_project(d, "sum"); rows = []
S = [("Paper's sample", d, {}), ("One row per project (first year)", p1, {}), ("One row per project (investment added up)", ps, {}),
     ("Blank support rows dropped", d[d.blank == 0], {}), ("Country fixed effects", d, {"fe": ("year", "country")}),
     ("Sector and type added", d, {"fe": ("year", "sector", "type")}), ("Without Brazil", d[d.country != "Brazil"], {}), ("Without China", d[d.country != "China"], {}),
     ("All investments, also below US$1 million", x[x.complete], {}),
     ("One row per project + country fixed effects", p1, {"fe": ("year", "country")}),
     ("One row per project + country fixed effects + sector and type", p1, {"fe": ("year", "country", "sector", "type")})]
for lab, s, k in S:
    s = s.reset_index(drop=True)
    for mod, kind, y in (("OLS on logs", "ols", "ln_inv"), ("PPML on dollars", "ppml", "inv"), ("PPML on logs", "ppml", "ln_inv")):
        if mod == "PPML on logs" and (s.ln_inv < 0).any(): continue
        a, b = m.fit(s, y, kind, "HC1", **k), m.fit(s, y, kind, "cluster", **k)
        rows.append((lab, mod, b.params["mdb"], a.tvalues["mdb"], b.tvalues["mdb"], b.pvalues["mdb"], 100 * (np.exp(b.params["mdb"]) - 1), len(s), s.country.nunique(), int(s.mdb.sum())))
R = pd.DataFrame(rows, columns=["check", "model", "coef", "t_robust", "t_country", "p_country", "percent_larger", "N", "countries", "supported"])
R.loc[R.model == "PPML on logs", "percent_larger"] = np.nan  # this coefficient is not a percentage of dollars
R.to_csv(c.OUT / "robustness.csv", index=False); print(R.round(3).to_string(index=False))
loo = []
for lab, s in (("all rows", d), ("one row per project", p1)):
    for k in sorted(s.country.unique()):
        t = s[s.country != k].reset_index(drop=True)
        for mod, kind, y in (("OLS on logs", "ols", "ln_inv"), ("PPML on dollars", "ppml", "inv")):
            f = m.fit(t, y, kind, "cluster"); loo.append((lab, mod, k, f.params["mdb"], f.pvalues["mdb"]))
L = pd.DataFrame(loo, columns=["rows", "model", "dropped", "coef", "p_country"]); L.to_csv(c.OUT / "leave_one_country_out.csv", index=False)
for k, g in L.groupby(["rows", "model"]): g = g.sort_values("coef"); print(k, "\n", pd.concat([g.head(3), g.tail(3)])[["dropped", "coef", "p_country"]].round(3).to_string(index=False), "max p", round(g.p_country.max(), 3))
r = d[d.duplicated("proj", keep=False)]; t = r.groupby("country").agg(repeated_projects=("proj", "nunique"), rows=("inv", "size"), supported_rows=("mdb", "sum")).reset_index().sort_values("rows", ascending=False)
t.to_csv(c.OUT / "repeated_projects.csv", index=False)  # counts by country; no project names
print("projects", d.proj.nunique(), "repeated rows", len(r), "supported projects first", p1.mdb.sum(), "any", ps.mdb.sum()); print(t.head(8).to_string(index=False))
