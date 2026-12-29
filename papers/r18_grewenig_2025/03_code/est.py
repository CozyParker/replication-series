"""Least squares with robust (HC1) or clustered errors, as in Stata."""
import numpy as np, pandas as pd
from scipy import stats
def reg(d, y, x, w=None, cl=None):
    d = d[d[[y] + x].notna().all(axis=1)]; X = np.column_stack([d[x].values.astype(float), np.ones(len(d))]); keep = [i for i in range(X.shape[1]) if i == X.shape[1] - 1 or X[:, i].std() > 0]; names = [(x + ['const'])[i] for i in keep]; X = X[:, keep]; Y = d[y].values.astype(float); W = np.ones(len(d)) if w is None else d[w].values.astype(float); W = W / W.mean()
    B = np.linalg.pinv((X * W[:, None]).T @ X, hermitian=True); b = B @ (X * W[:, None]).T @ Y; u = Y - X @ b; n = len(d); k = int(np.linalg.matrix_rank(X)); S = X * (W * u)[:, None]
    if cl is None: V = B @ (S.T @ S) @ B * n / (n - k); df = n - k
    else: g = pd.factorize(d[cl])[0]; G = g.max() + 1; Q = np.zeros((G, S.shape[1])); np.add.at(Q, g, S); V = B @ (Q.T @ Q) @ B * G / (G - 1) * (n - 1) / (n - k); df = G - 1
    se = np.sqrt(np.diag(V)); r = pd.DataFrame({'b': b, 'se': se, 'p': 2 * stats.t.sf(abs(b / se), df)}, names); m = np.average(Y, weights=W); r.attrs.update(n=n, r2=1 - (W * u * u).sum() / (W * (Y - m) ** 2).sum(), V=pd.DataFrame(V, names, names), df=df); return r
def combo(r, c):
    k = list(c); v = np.array([c[i] for i in k]); b = v @ r.b[k].values; s = np.sqrt(v @ r.attrs['V'].loc[k, k].values @ v); return b, s, 2 * stats.t.sf(abs(b / s), r.attrs['df'])
def holm(p):
    p = pd.Series(p); o = p.sort_values(); m = len(p); return (o * np.arange(m, 0, -1)).cummax().clip(upper=1).reindex(p.index)
