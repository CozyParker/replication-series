"""Planned checks P2 to P15 of 01_identification.md."""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
from multiprocessing import Pool
import pandas as pd
from data import *
from est import re, fe
d = load(); h = head(d); rows = []
L, C = ["cbi", "l_ln"], dict(cl=True)
def add(i, what, r, unit="log"):
    rows.append(dict(id=i, check=what, unit=unit, b=r["b"]["cbi"], se=r["se"]["cbi"], lo=r["lo"]["cbi"], hi=r["hi"]["cbi"], p=r["p"]["cbi"], n=r["n"], countries=r["countries"], lag=next((v for k, v in r["b"].items() if k.startswith("l_")), None)))
def both(i, what, z, y="inf_ln", x=L, unit="log"):
    add(i, what + ": headline model", re(z, y, x, cl=True), unit); add(i, what + ": country and year effects", fe(z, y, x), unit)
add("P0", "Headline, conventional standard errors", re(h, "inf_ln", L))
n = d.dropna(subset=["inf_ln", "cbi"])
add("P2", "No lagged inflation, random effects", re(n, "inf_ln", ["cbi"])); add("P2", "No lagged inflation, country effects", fe(n, "inf_ln", ["cbi"], years=False, cl=False))
add("P3", "Headline, clustered by country", re(h, "inf_ln", L, cl=True))
add("P4", "Country and year effects", fe(h, "inf_ln", L)); add("P5", "Country and year effects, no lagged inflation", fe(n, "inf_ln", ["cbi"]))
iraq = (h.cowcode == 645) & h.year.isin([1981, 1982]); both("P6", "Without Iraq 1981", h[~iraq])
q = h.dropna(subset=["D", "l_D"]); both("P7", "Bounded inflation D, points", q, "D", ["cbi", "l_D"], "points")
both("P8", "Consumer prices only", h[h.cpi & h.l_cpi])
both("P10", "Without inflation above 100%", h[(h.inf_imp <= 100) & (h.l_inf <= 100)])
for a, b in ((1971, 1989), (1990, 2007), (2008, 2022)): add("P11", f"Country and year effects, {a} to {b}", fe(h[h.year.between(a, b)], "inf_ln", L))
both("P12", "Without OECD countries", h[h.oecd != 1])
add("P13", "Headline plus year effects", re(h, "inf_ln", L, cl=True, years=True))
t = pd.DataFrame(rows); t.to_csv(OUT / "checks.csv", index=False); print(t.round(4).to_string())
def drop(c):
    z = h[h.cowcode != c]; a, b = re(z, "inf_ln", L, cl=True), fe(z, "inf_ln", L)
    return dict(without=h.cname[h.cowcode == c].iloc[0], headline=a["b"]["cbi"], headline_p=a["p"]["cbi"], effects=b["b"]["cbi"], effects_p=b["p"]["cbi"])
with Pool(4) as pool: o = pool.map(drop, sorted(h.cowcode.unique()))
o = pd.DataFrame(o); o.to_csv(OUT / "leave_one_country_out.csv", index=False)
print("P9", o.describe().loc[["min", "max"]].round(4).to_string()); print(o.sort_values("effects").iloc[[0, 1, -2, -1]].round(4).to_string()); print(o.sort_values("headline").iloc[[0, 1, -2, -1]].round(4).to_string())
v = h.groupby("cowcode").cbi.agg(["min", "max"]); print("P14 countries that change:", int((v["max"] - v["min"] > 1e-9).sum()), "of", len(v))
i = d[d.cname == "India"][["year", "lvaw_garriga", "inf_imp"]]; i.to_csv(OUT / "india.csv", index=False); print("P15", i.groupby("lvaw_garriga").year.agg(["min", "max"]))
w = h.groupby("year").agg(cbi=("cbi", "mean"), median_inflation=("inf_imp", "median"), countries=("cbi", "size")); w.to_csv(OUT / "world_by_year.csv"); print(w.iloc[[0, 9, 19, 29, 39, 51]].round(3))
