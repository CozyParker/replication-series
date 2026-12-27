"""Tests of the risk scales, the estimator and the interaction coding. Run: pytest 03_code/tests"""
import sys, pathlib
import numpy as np, pandas as pd, statsmodels.api as sm
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import config as c
from mixedml import fit
from models import design

def sim(seed=1, G=73, n=2215):
    r = np.random.default_rng(seed)
    g = np.r_[np.arange(G), r.choice(G, n - G, p=r.dirichlet(np.ones(G) * .4))]
    X = np.c_[np.ones(n), r.normal(size=(n, 2))]
    return X @ [3.6, .36, .68] + r.normal(size=G)[g] * .4 + r.normal(size=n) * .7, X, g

def test_scales():
    t = np.array([2, 9]); i = 1 + np.log(12) - np.log(13 - t)
    assert np.allclose(np.log(t), [.6931472, 2.197225], atol=1e-6) and np.allclose(i, [1.087011, 2.098612], atol=1e-6)

def test_estimator_against_statsmodels():
    y, X, g = sim()
    for reml in (False, True):
        a, b = fit(y, X, g, reml), sm.MixedLM(y, X, groups=g).fit(reml=reml)
        assert np.allclose(a["b"], b.fe_params, atol=1e-5) and np.allclose(a["se"]["model"], b.bse_fe, rtol=1e-3) and abs(a["ll"] - b.llf) < 1e-3

def test_country_se_against_direct_formula():
    y, X, g = sim(2); a = fit(y, X, g); A = B = 0
    for j in np.unique(g):
        i = g == j; Vi = np.linalg.inv(a["s2_e"] * np.eye(i.sum()) + a["s2_u"])
        u = X[i].T @ Vi @ (y[i] - X[i] @ a["b"]); A = A + X[i].T @ Vi @ X[i]; B = B + np.outer(u, u)
    V = np.linalg.inv(A) @ B @ np.linalg.inv(A) * 73 / 72
    assert np.allclose(a["se"]["country"], np.sqrt(np.diag(V)), rtol=1e-8)

def test_lag_and_interaction():
    x = pd.read_parquet(c.CLEAN / "analysis.parquet")
    assert (x.lag == x.year - 1).all()
    X = design(x, 14); assert abs(X.TypePPP10.mean()) < 1e-9 and set(X.DirectNeg) == {0, 1}
