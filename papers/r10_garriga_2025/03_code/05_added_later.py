"""Looks added after the results were seen, whichever way they point. NOT in 01_identification.md.
The leave-one-out and the bounded measure on measured consumer prices were asked for by the audit."""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
from multiprocessing import Pool
import pandas as pd
from data import *
from est import fe
d = load(); h = head(d); rows = []
def add(item, value, p=None, lo=None, hi=None, n=None): rows.append(dict(item=item, value=value, p=p, lo=lo, hi=hi, n=n))
# a typical strengthening of the law: the median rise in the score from one year to the next, inside the sample
r = h.groupby("cowcode").cbi.diff().where(h.groupby("cowcode").year.diff() == 1); up = r[r > 1e-9]; add("median rise in the score, all rises in the sample", up.median(), n=len(up))
f = fe(h, "D", ["cbi", "l_D"]); D0 = 1000 / 110                                      # 10% inflation on the bounded scale
def less(b): x = D0 + b * up.median(); return 10 - 100 * x / (100 - x)
add("less inflation next year for that rise, at 10% inflation, points", less(f["b"]["cbi"]), lo=less(f["hi"]["cbi"]), hi=less(f["lo"]["cbi"]))
m = h[~h.cpi]; add("inflation values in the sample that are filled in", len(m), n=len(h)); add("of these, with a GDP deflator in the file", m.InflationGDPdeflator.notna().sum())
q = d[d.InflationCP.isna() & d.inf_imp.notna() & d.InflationGDPdeflator.notna()]; k = (q.inf_imp * q.InflationGDPdeflator).sum() / (q.InflationGDPdeflator ** 2).sum()
add("filled value as a multiple of the deflator", k, n=len(q)); add("largest gap from that rule", (q.inf_imp - k * q.InflationGDPdeflator).abs().max())
c = h[h.cpi & h.l_cpi]; r = fe(c, "D", ["cbi", "l_D"]); add("consumer prices only, bounded inflation, country and year effects", r["b"]["cbi"], r["p"]["cbi"], r["lo"]["cbi"], r["hi"]["cbi"], r["n"])
def drop(x): r = fe(c[c.cowcode != x], "inf_ln", ["cbi", "l_ln"]); return dict(without=c.cname[c.cowcode == x].iloc[0], b=r["b"]["cbi"], p=r["p"]["cbi"])
with Pool(4) as pool: o = pd.DataFrame(pool.map(drop, sorted(c.cowcode.unique())))
o.to_csv(OUT / "leave_one_country_out_consumer_prices.csv", index=False)
add("consumer prices only, country and year effects: runs without one country where p is 0.05 or more", (o.p >= .05).sum(), n=len(o))
t = pd.DataFrame(rows); t.to_csv(OUT / "added_later.csv", index=False, float_format="%.6g"); print(t.to_string()); print(o.b.min(), o.b.max(), o.p.max())
# the paper's Table 1: the five scores after 1969
v = ["lvau_garriga", "lvaw_garriga", "lvaw_garriga2016", "lvaw_bh", "lvaw_ro"]; z = d[d.year > 1969]
s = z[v].agg(["count", "mean", "std", "min", "max"]).T; s["correlation_with_author"] = z[v].corr()["lvaw_garriga"]; s.to_csv(OUT / "table1.csv", float_format="%.6g"); print(s.round(3).to_string())
