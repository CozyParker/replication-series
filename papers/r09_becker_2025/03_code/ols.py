"""Estimators for 01_identification.md: OLS with country effects removed by demeaning,
clustered standard errors with Stata's small-sample factor, IV with one instrument,
and a wild cluster bootstrap. Written by Claude (AI); original code, not the author's."""
import numpy as np, pandas as pd
from scipy import stats

def codes(a): return pd.factorize(np.asarray(a))[0]

def demean(M, g, w):
    M = np.asarray(M, float); one = M.ndim == 1
    if one: M = M[:, None]
    W = np.bincount(g, w); out = np.empty_like(M)
    for j in range(M.shape[1]):
        out[:, j] = M[:, j] - (np.bincount(g, w * M[:, j]) / W)[g]
    return out[:, 0] if one else out

def _meat(S, g):
    G = g.max() + 1
    A = np.column_stack([np.bincount(g, S[:, j], G) for j in range(S.shape[1])])
    return A.T @ A

def fit(y, X, fe, cl=None, w=None, cl2=None, Z=None):
    """First column(s) of X are reported. fe: absorbed groups. cl: cluster (None = robust HC1).
    Z: instrument replacing the first column of X. Redundant columns are dropped."""
    y = np.asarray(y, float); X = np.asarray(X, float)
    if X.ndim == 1: X = X[:, None]
    n = len(y); w = np.ones(n) if w is None else np.asarray(w, float)
    f = codes(fe); nf = f.max() + 1
    yd, Xd = demean(y, f, w), demean(X, f, w)
    keep = []; Q = np.zeros((n, 0)); r = np.sqrt(w)
    for j in range(Xd.shape[1]):
        v = Xd[:, j] * r; s = np.linalg.norm(v)
        u = v - Q @ (Q.T @ v); u -= Q @ (Q.T @ u)
        if s > 1e-8 and np.linalg.norm(u) > 1e-6 * s:
            keep.append(j); Q = np.column_stack([Q, u / np.linalg.norm(u)])
    Xd = Xd[:, keep]; H = Xd.copy()
    if Z is not None: H[:, 0] = demean(Z, f, w)
    B = np.linalg.inv(H.T @ (w[:, None] * Xd)); b = B @ (H.T @ (w * yd))
    e = yd - Xd @ b; S = H * (w * e)[:, None]; k = Xd.shape[1] + nf
    if cl is None:
        V = B @ (S.T @ S) @ B.T * n / (n - k); df = n - k; G = None
    else:
        def v(g): 
            G = g.max() + 1
            return B @ _meat(S, g) @ B.T * G / (G - 1) * (n - 1) / (n - k)
        g = codes(cl); G = g.max() + 1; V = v(g); df = G - 1
        if cl2 is not None:
            h = codes(cl2); V = V + v(h) - v(codes(g.astype(np.int64) * (h.max() + 1) + h))
            df = min(G, h.max() + 1) - 1
    se = np.sqrt(np.diag(V)); tcrit = stats.t.ppf(.975, df)
    out = dict(b=b, se=se, p=2 * stats.t.sf(abs(b / se), df), lo=b - tcrit * se, hi=b + tcrit * se,
               n=n, clusters=G, kept=keep)
    if Z is not None:
        fs = fit(X[:, 0], np.column_stack([Z, X[:, 1:]]), fe, cl, w)
        out['F'] = (fs['b'][0] / fs['se'][0]) ** 2
    return out

def wild(y, x, fe, cl, reps=9999, seed=20261229):
    """Wild cluster bootstrap-t for the only regressor, null imposed, Webb six-point weights."""
    f, g = codes(fe), codes(cl); n = len(f); one = np.ones(n)
    x = demean(x, f, one); u = demean(y, f, one)
    F, G = f.max() + 1, g.max() + 1; nc = np.bincount(f)
    s = np.bincount(g, x * u, G); xx = np.bincount(g, x * x, G); S = xx.sum()
    cell = g * F + f
    U = np.bincount(cell, u, G * F).reshape(G, F); A = np.bincount(cell, x, G * F).reshape(G, F)
    def t(w):
        b = w @ s / S
        m = (w @ U) / nc
        sc = w * s - m @ A.T - b[:, None] * xx
        return b / (np.sqrt((sc ** 2).sum(1)) / S)
    t0 = t(np.ones((1, G)))[0]
    v = np.array([-np.sqrt(1.5), -1, -np.sqrt(.5), np.sqrt(.5), 1, np.sqrt(1.5)])
    W = np.random.default_rng(seed).choice(v, (reps, G))
    return float((1 + (abs(t(W)) >= abs(t0)).sum()) / (reps + 1))
