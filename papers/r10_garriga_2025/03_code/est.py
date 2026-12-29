"""Estimators for 01_identification.md. Written by Claude (AI); original code, not the author's.
re: random effects by GLS, Swamy-Arora components for unbalanced panels, as in Stata's xtreg, re.
fe: country effects, with or without year effects, clustered by country."""
import numpy as np, pandas as pd
from scipy import stats

def cluster_v(X, e, g, B, k):
    G = g.max() + 1; n = len(e); S = X * e[:, None]
    A = np.column_stack([np.bincount(g, S[:, j], G) for j in range(X.shape[1])])
    return B @ (A.T @ A) @ B * G / (G - 1) * (n - 1) / (n - k), G

def pack(b, V, df, n, G, names, **kw):
    b, V = b[:len(names)], V[:len(names), :len(names)]
    se = np.sqrt(np.diag(V)); c = stats.t.ppf(.975, df) if df else stats.norm.ppf(.975)
    p = 2 * (stats.t.sf(abs(b / se), df) if df else stats.norm.sf(abs(b / se)))
    return dict(b=dict(zip(names, b)), se=dict(zip(names, se)), p=dict(zip(names, p)), lo=dict(zip(names, b - c * se)),
                hi=dict(zip(names, b + c * se)), n=n, countries=G, V=pd.DataFrame(V, names, names), df=df, **kw)

def re(d, y, x, cl=False, years=False):
    """Conventional standard errors and normal p-values unless cl. years adds year dummies."""
    X = d[x].to_numpy(float)
    if years: X = np.column_stack([X, pd.get_dummies(d.year, drop_first=True).to_numpy(float)])
    Y = d[y].to_numpy(float); g = pd.factorize(d.cowcode)[0]; G = g.max() + 1; T = np.bincount(g); n = len(Y); k = X.shape[1]
    m = lambda a: np.bincount(g, a) / T
    Ym = m(Y); Xm = np.column_stack([m(X[:, j]) for j in range(k)])
    yw, Xw = Y - Ym[g], X - Xm[g]
    ew = yw - Xw @ np.linalg.lstsq(Xw, yw, rcond=None)[0]
    s2e = ew @ ew / (n - G - np.linalg.matrix_rank(Xw))
    Z = np.column_stack([np.ones(G), Xm]); eb = Ym - Z @ np.linalg.lstsq(Z, Ym, rcond=None)[0]
    s2u = max(0., eb @ eb / (G - np.linalg.matrix_rank(Z)) - s2e / stats.hmean(T))
    th = (1 - np.sqrt(s2e / (T * s2u + s2e)))[g]
    ys = Y - th * Ym[g]; Xs = np.column_stack([X - th[:, None] * Xm[g], 1 - th]); k += 1
    B = np.linalg.inv(Xs.T @ Xs); b = B @ Xs.T @ ys; e = ys - Xs @ b
    if cl:
        V, _ = cluster_v(Xs, e, g, B, k); V *= (n - k) / (n - 1)          # as xtreg, re vce(cluster): G/(G-1) only
    else: V = B * (e @ e) / (n - k)
    return pack(b, V, None, n, G, x, s2u=s2u, theta=(float(th.min()), float(th.max())))

def fe(d, y, x, years=True, cl=True):
    X = d[x].to_numpy(float); q = X.shape[1]
    if years: X = np.column_stack([X, pd.get_dummies(d.year, drop_first=True).to_numpy(float)])
    Y = d[y].to_numpy(float); g = pd.factorize(d.cowcode)[0]; T = np.bincount(g); n = len(Y)
    m = lambda a: (np.bincount(g, a) / T)[g]
    Y = Y - m(Y); X = X - np.column_stack([m(X[:, j]) for j in range(X.shape[1])])
    X = np.column_stack([X[:, :q], X[:, q:][:, (X[:, q:] ** 2).sum(0) > 1e-9]])
    B = np.linalg.pinv(X.T @ X); e = Y - X @ (B @ X.T @ Y); b = B @ X.T @ Y; k = np.linalg.matrix_rank(X)
    if cl:
        V, G = cluster_v(X, e, g, B, k + 1); df = G - 1                   # country effects nested in clusters
    else: G = g.max() + 1; df = n - G - k; V = B * (e @ e) / df
    return pack(b, V, df, n, G, x)
