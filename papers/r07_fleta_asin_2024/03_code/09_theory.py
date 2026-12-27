"""Theory test (stage S5T). Implements 07_theory_plan.md, which was fixed before any test was run."""
import numpy as np, pandas as pd
import config as c
from mixedml import fit, pvalue
from models import design

PROJECT = ["DSolar", "DWind", "DHydroL", "DHydroS", "DWaste", "DBiogas", "DBiomass", "DGeothermal", "LogCap"]
BASE = ["GDPpercap", "D97_02", "D03_08", "D09_13", "DEurope", "DAsia", "DAmerica"] + PROJECT[1:]
x = pd.read_parquet(c.CLEAN / "analysis.parquet")
x = x[x.CreditPrivate.notna()].copy()
x["Credit"] = x.CreditPrivate / 10
x["PrivateOwned"] = x.TypePPP10.isin([8, 9]).astype(float)
one = x.sort_values(["year", "obs"]).drop_duplicates(["country", "Projectname"])
no = lambda d: d[~((d.country == "Brazil") & (d.TypePPP10 == 5))]
SAMPLES = {"one row per project": one, "one row per project, no Brazil BROT": no(one), "all rows": x, "all rows, no Brazil BROT": no(x)}
one.select_dtypes("number").assign(country=one.country).to_csv(c.CLEAN / "theory_for_r.csv", index=False)  # for 10_theory_check.R
rows = []


def add(test, sample, v, b, se, d, p=None, note=""):
    rows.append((test, sample, v, b, se, pvalue(b, se) if p is None else p, len(d), d.country.nunique(), note))


def mixed(d, X, y):
    X = X.loc[:, X.nunique() > 1].assign(const=1.0)
    r = fit(d[y], X, d.country)
    return dict(zip(X.columns, r["b"])), dict(zip(X.columns, r["se"]["country"])), r, list(X.columns)


def codes(d): return np.unique(d.country, return_inverse=True)[1]


def demean(a, g):
    n = np.bincount(g)
    return a - np.column_stack([np.bincount(g, a[:, j]) / n for j in range(a.shape[1])])[g]


def fe_setup(d, extra):
    """Demeaned outcome and controls. Region drops out with country fixed effects."""
    g = codes(d)
    Z = d[[v for v in BASE if v not in ("DEurope", "DAsia", "DAmerica")] + extra].astype(float).to_numpy()
    Z = demean(Z, g); Z = Z[:, np.abs(Z).max(0) > 1e-9]
    return g, Z, np.linalg.pinv(Z)


def fe_coef(y, xt, g, k):
    """Coefficient and clustered error of a regressor already cleared of the controls. y may hold several columns."""
    G, N, D = g.max() + 1, len(xt), xt @ xt
    b = xt @ y / D
    u = y - np.outer(xt, b)
    S = np.zeros((G, y.shape[1])); np.add.at(S, g, xt[:, None] * u)
    return b, np.sqrt(G / (G - 1) * (N - 1) / (N - k) * (S ** 2).sum(0)) / D


def threshold(d, reps=999):
    """Largest clustered t-statistic of a jump at credit level g; p-value by wild cluster bootstrap with no jump imposed."""
    g, Z, P = fe_setup(d, ["Credit"])
    res = lambda a: a - Z @ (P @ a)
    y = res(demean(d[["TypePPP10"]].to_numpy(float), g))
    grid = np.unique(np.percentile(d.Credit, np.arange(10, 90.5, 1)))
    J = [res(demean((d.Credit.to_numpy() > q).astype(float)[:, None], g))[:, 0] for q in grid]
    ok = [i for i, j in enumerate(J) if j @ j > 1e-6]
    k = Z.shape[1] + 1
    est = {i: fe_coef(y, J[i], g, k) for i in ok}
    # the level that fits best (smallest sum of squares) is the threshold estimate
    best = max(ok, key=lambda i: (J[i] @ y[:, 0]) ** 2 / (J[i] @ J[i]))
    W = np.random.default_rng(c.SEED).choice([-1., 1.], size=(g.max() + 1, reps))
    Y = res(y * W[g])
    top = lambda Y: np.max([np.abs(np.divide(*fe_coef(Y, J[i], g, k))) for i in ok], axis=0)
    p = (top(Y) >= top(y)[0]).mean()
    b, se = est[best]
    inside = (d.Credit > grid[best]).groupby(d.country).nunique().eq(2).sum()
    return grid[best] * 10, b[0], se[0], p, inside


for name, d in SAMPLES.items():
    X = d[["Credit"] + BASE].astype(float)
    b, se, *_ = mixed(d, X, "TypePPP10"); add("T1 Risk step on credit", name, "Credit, 10 points", b["Credit"], se["Credit"], d)
    g, Z, P = fe_setup(d, []); res = lambda a: a - Z @ (P @ a)
    bb, ss = fe_coef(res(demean(d[["TypePPP10"]].to_numpy(float), g)), res(demean(d[["Credit"]].to_numpy(), g))[:, 0], g, Z.shape[1] + 1)
    add("T2 Within country", name, "Credit, 10 points", bb[0], ss[0], d)
    q, tb, ts, tp, inside = threshold(d)
    add("T3 Threshold jump", name, f"Credit above {q:.1f}% of GDP", tb, ts, d, tp, f"{inside} countries cross the level; bootstrap p-value")
    Q = X.assign(Credit2=X.Credit ** 2)
    b, se, r, cols = mixed(d, Q, "TypePPP10"); tp = -b["Credit"] / (2 * b["Credit2"]) * 10
    add("T4 Curve", name, "Credit squared", b["Credit2"], se["Credit2"], d, note=f"turning point {tp:.0f}% of GDP; data {d.CreditPrivate.min():.0f} to {d.CreditPrivate.max():.0f}")
    M = design(d, 3); cen = lambda s: s - s.mean()
    M = M.assign(TypePPP10=cen(M.TypePPP10), Credit=cen(d.Credit)); M["Inter"] = M.TypePPP10 * M.Credit
    b, se, *_ = mixed(d, M, "LogPI")
    for v, l in (("Inter", "Risk step x credit"), ("TypePPP10", "Risk step at average credit"), ("Credit", "Credit, 10 points")): add("T5 Log private investment", name, l, b[v], se[v], d)
    b, se, *_ = mixed(d, X, "PrivateOwned"); add("T6 Private ownership", name, "Credit, 10 points", b["Credit"], se["Credit"], d)

for name in ("one row per project", "one row per project, no Brazil BROT"):
    d = SAMPLES[name]; loo = {}
    for k in d.country.unique():
        e = d[d.country != k]; b, se, *_ = mixed(e, e[["Credit"] + BASE].astype(float), "TypePPP10"); loo[k] = (b["Credit"], pvalue(b["Credit"], se["Credit"]))
    L = pd.DataFrame(loo, index=["coef", "p"]).T
    for k in (L.coef.idxmin(), L.coef.idxmax()): rows.append(("T1 leave one country out", name, f"without {k}", L.coef[k], np.nan, L.p[k], np.nan, len(L) - 1, f"p below 0.05 in {(L.p < .05).sum()} of {len(L)} runs"))
    # Rival: share of variation explained by each set alone (R-squared adjusted for the number of terms)
    y = d.TypePPP10.to_numpy(float)
    def r2(A):
        A = np.column_stack([np.ones(len(d)), A]); u = y - A @ np.linalg.lstsq(A, y, rcond=None)[0]; k = np.linalg.matrix_rank(A)
        return 1 - (u @ u / (len(y) - k)) / y.var(ddof=1)
    C = pd.get_dummies(d.country, drop_first=True).to_numpy(float)
    for l, A in (("credit alone", d[["Credit"]]), ("credit and income", d[["Credit", "GDPpercap"]]), ("period, technology, capacity", d[["D97_02", "D03_08", "D09_13"] + PROJECT[1:]]), ("country alone", C), ("country and credit", np.column_stack([C, d.Credit]))):
        rows.append(("Rival: adjusted R-squared", name, l, r2(np.asarray(A, float)), np.nan, np.nan, len(d), d.country.nunique(), ""))
R = pd.DataFrame(rows, columns=["test", "sample", "variable", "coef", "se_country", "p", "N", "countries", "note"])
R.to_csv(c.OUT / "theory_tests.csv", index=False); print(R.round(4).to_string(index=False))
