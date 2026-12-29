"""Household and week effects by dummies taken out in turn; errors by group as in Stata's xtreg, fe vce(cluster)."""
import numpy as np, pandas as pd
from scipy import stats


def dums(g): return pd.get_dummies(g, drop_first=True).to_numpy(float)


def basis(d, fe=('hh', 'week')):
    """Orthonormal basis of the fixed effects."""
    M = np.column_stack([np.ones(len(d))] + [dums(d[f]) for f in fe]); u, s, _ = np.linalg.svd(M, full_matrices=False)
    return u[:, s > 1e-9 * s[0]]


def ols(d, y, X, fe=('hh', 'week'), cl='hh', Q=None):
    Q = basis(d, fe) if Q is None else Q
    y, X = np.asarray(y, float), np.asarray(X, float); y = y - Q @ (Q.T @ y); X = X - Q @ (Q.T @ X)
    A = np.linalg.inv(X.T @ X); b = A @ X.T @ y; u = y - X @ b
    g = pd.factorize(d[cl])[0]; G = g.max() + 1; S = np.zeros((G, X.shape[1])); np.add.at(S, g, X * u[:, None])
    # Stata xtreg, fe: households nested in clusters are not counted as parameters
    n = len(y); k = X.shape[1] + 1 + (Q.shape[1] - 1 - (d.hh.nunique() - 1) if 'hh' in fe else Q.shape[1] - 1)
    V = A @ (S.T @ S) @ A * G / (G - 1) * (n - 1) / (n - k); se = np.sqrt(np.diag(V))
    return dict(b=b, se=se, p=2 * stats.t.sf(np.abs(b / se), G - 1), V=V, G=G, n=n, u=u, X=X, crit=stats.t.ppf(.975, G - 1))


def lin(r, c):
    c = np.asarray(c, float); b = c @ r['b']; se = np.sqrt(c @ r['V'] @ c); return b, se, 2 * stats.t.sf(abs(b / se), r['G'] - 1)


def redraw(d, n, seed):
    """New draws of the offer inside village and sex groups; one column per draw, one row per household week."""
    h = d.groupby('hh')[['village', 'female', 'T']].first(); rng = np.random.default_rng(seed); T = np.zeros((len(h), n))
    for _, i in h.reset_index().groupby(['village', 'female']).groups.items():
        t = h['T'].to_numpy()[i]
        for j in range(n): T[i, j] = rng.permutation(t)
    return T[h.index.get_indexer(d.hh)]
