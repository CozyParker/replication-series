"""Estimators: OLS and PPML (Poisson pseudo maximum likelihood) with dummies, several standard errors."""
import numpy as np, pandas as pd, statsmodels.api as sm
import config as c
def design(d, extra=(), fe=("year",), main=("mdb",)):
    X = d[c.CONTROLS + list(main) + list(extra)].astype(float).copy()
    X["const"] = 1.0
    for f in fe: X = X.join(pd.get_dummies(d[f].astype(str), prefix=f, drop_first=True, dtype=float))
    return X
def fit(d, y, kind, cov="HC1", **k):
    X = design(d, **k); g = pd.factorize(d.country)[0]
    kw = {"cov_type": "cluster", "cov_kwds": {"groups": g}} if cov == "cluster" else {"cov_type": cov}
    m = sm.OLS(d[y].astype(float), X) if kind == "ols" else sm.GLM(d[y].astype(float), X, family=sm.families.Poisson())
    return m.fit(**kw) if kind == "ols" else m.fit(maxiter=200, tol=1e-10, **kw)
def main_sample(x, all_years=False): return x[(x.complete95 if all_years else x.complete) & (x.inv >= c.MIN_INVESTMENT)].reset_index(drop=True)
def by_project(x, how="first"):
    x = x.sort_values(["proj", "year"], kind="stable")
    f = x.drop_duplicates("proj").copy()
    if how == "sum":
        a = x.groupby("proj").agg(inv=("inv", "sum"), mdb=("mdb", "max")); f["inv"], f["mdb"] = f.proj.map(a.inv), f.proj.map(a.mdb); f["ln_inv"] = np.log(f.inv)
    return f.reset_index(drop=True)
