"""Theory test T1 to T4 of 07_theory_plan.md."""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
from multiprocessing import Pool
import numpy as np, pandas as pd
from scipy import stats
from data import *
from est import fe
d = load(); h = head(d).dropna(subset=["dem", "D", "l_D"]).copy(); h["prod"] = h.cbi * h.dem; rows = []
def add(t, r, k): rows.append(dict(test=t, term=k, b=r["b"][k], se=r["se"][k], lo=r["lo"][k], hi=r["hi"][k], p=r["p"][k], n=r["n"], countries=r["countries"]))
X = ["cbi", "dem", "prod"]; r1 = fe(h, "D", X + ["l_D"]); r2 = fe(h, "D", X)
for t, r in (("T1", r1), ("T2", r2)):
    for k in X: add(t, r, k)
for lab, s, r in [(l, s, r1) for l, s in (("least democratic", 0), ("most democratic", 1))]:
    b = r["b"]["cbi"] + s * r["b"]["prod"]; v = r["V"]; se = np.sqrt(v.loc["cbi", "cbi"] + s * s * v.loc["prod", "prod"] + 2 * s * v.loc["cbi", "prod"])
    c = stats.t.ppf(.975, r["df"]); rows.append(dict(test="T1 slope", term=lab, b=b, se=se, lo=b - c * se, hi=b + c * se, p=2 * stats.t.sf(abs(b / se), r["df"]), n=r["n"], countries=r["countries"]))
G = {"autocracy": h.l_pol <= -6, "middle": h.l_pol.between(-5, 5), "democracy": h.l_pol >= 6}
for k, m in G.items(): h["c_" + k] = h.cbi * m; h["g_" + k] = m.astype(float)
x3 = ["c_autocracy", "c_middle", "c_democracy", "g_middle", "g_democracy", "l_D"]; r3 = fe(h, "D", x3)
for k in x3[:3]: add("T3", r3, k)
for o in ("c_autocracy", "c_democracy"):
    v = r3["V"]; b = r3["b"]["c_middle"] - r3["b"][o]; se = np.sqrt(v.loc["c_middle", "c_middle"] + v.loc[o, o] - 2 * v.loc["c_middle", o])
    rows.append(dict(test="T3 difference", term="middle minus " + o[2:], b=b, se=se, p=2 * stats.t.sf(abs(b / se), r3["df"]), n=r3["n"], countries=r3["countries"]))
t = pd.DataFrame(rows); t.to_csv(OUT / "theory.csv", index=False); print(t.round(3).to_string()); print("smallest product T1 could find:", round(2.8 * r1["se"]["prod"], 2))
def drop(c):
    r = fe(h[h.cowcode != c], "D", X + ["l_D"]); return dict(without=h.cname[h.cowcode == c].iloc[0], product=r["b"]["prod"], p=r["p"]["prod"])
with Pool(4) as pool: o = pool.map(drop, sorted(h.cowcode.unique()))
o = pd.DataFrame(o); o.to_csv(OUT / "theory_leave_one_country_out.csv", index=False); print(o.sort_values("product").iloc[[0, 1, -2, -1]].round(3).to_string(), o.p.min(), o.p.max())
