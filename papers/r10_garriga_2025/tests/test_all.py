"""Second software package and lock check. Run: python tests/test_all.py (needs R10_RAW)."""
import hashlib, pathlib, sys, warnings
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / "03_code")); warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from linearmodels.panel import PanelOLS, RandomEffects
from data import *
h = head(load()); z = h.set_index(["cowcode", "year"]).assign(const=1.)
C = pd.read_csv(OUT / "checks.csv").set_index("check"); T = pd.read_csv(OUT / "theory.csv").set_index(["test", "term"])
def two(d, y, x): return PanelOLS(d[y], d[x], entity_effects=True, time_effects=True).fit(cov_type="clustered", cluster_entity=True)
def same(a, b, tol=1e-6): assert np.allclose(a, b, rtol=tol), (a, b)
r = RandomEffects(z.inf_ln, z[["const", "cbi", "l_ln"]]).fit(small_sample=True); same([r.params.cbi, r.std_errors.cbi], C.loc["Headline, conventional standard errors", ["b", "se"]].astype(float)); print("headline agrees")
def fe_same(f, k, row): same(f.params[k], row.b); same(f.std_errors[k], row.se, .012); print(k, "agrees")      # linearmodels counts country effects in the small-sample factor
fe_same(two(z, "inf_ln", ["cbi", "l_ln"]), "cbi", C.loc["Country and year effects"])
fe_same(two(z, "D", ["cbi", "l_D"]), "cbi", C.loc["Bounded inflation D, points: country and year effects"])
q = z.dropna(subset=["dem", "D", "l_D"]); q = q.assign(prod=q.cbi * q.dem); fe_same(two(q, "D", ["cbi", "dem", "prod", "l_D"]), "prod", T.loc[("T1", "prod")])
for line in (P / "LOCK.txt").read_text().splitlines()[1:]:
    s, n = line.split(); assert hashlib.sha256((P / n).read_bytes()).hexdigest() == s
print("locked files unchanged")
