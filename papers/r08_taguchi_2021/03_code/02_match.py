"""Match Tables 6 and 7, column (a). -> all_coefficients.csv, standard_errors.csv"""
import numpy as np, pandas as pd
import config as c, models as m
x = pd.read_parquet(c.CLEAN / "analysis.parquet"); rows = []; se = []
for smp, d in (("main", m.main_sample(x)), ("1996 kept", m.main_sample(x, True))):
    for lab, kind, y, P in (("OLS on logs", "ols", "ln_inv", c.PAPER_OLS), ("PPML on dollars", "ppml", "inv", c.PAPER_PPML), ("PPML on logs", "ppml", "ln_inv", c.PAPER_PPML)):
        fits = {v: m.fit(d, y, kind, v) for v in ("nonrobust", "HC1", "cluster")}
        for v in c.CONTROLS + ["mdb"]:
            f = fits["HC1"]; rows.append((smp, lab, v, P[v][0], P[v][1], f.params[v], f.tvalues[v], len(d)))
        se.append((smp, lab, fits["HC1"].params["mdb"], P["mdb"][1]) + tuple(fits[v].tvalues["mdb"] for v in fits) + (fits["cluster"].bse["mdb"], fits["cluster"].pvalues["mdb"], len(d), d.country.nunique()))
R = pd.DataFrame(rows, columns=["sample", "model", "variable", "paper_coef", "paper_t", "coef", "t_robust", "N"]); R.to_csv(c.OUT / "all_coefficients.csv", index=False)
S = pd.DataFrame(se, columns=["sample", "model", "coef", "paper_t", "t_plain", "t_robust", "t_country", "se_country", "p_country", "N", "countries"]); S.to_csv(c.OUT / "standard_errors.csv", index=False)
print(R.round(3).to_string(index=False)); print(S.round(3).to_string(index=False))
