"""Estimators for 01_identification.md. Written by Claude (AI); original code, not the authors'."""
import numpy as np, pandas as pd
from scipy import stats

def design(d, x, fe=None, scale=True):
    """Regressors, constant, area effects. Columns after the first are standardised for numerical accuracy; fit() converts back."""
    c = d[x].to_numpy(float).copy(); c[:, 1:] = (c[:, 1:] - c[:, 1:].mean(0)) / np.where(c[:, 1:].std(0) > 0, c[:, 1:].std(0), 1) if scale else c[:, 1:]
    c = [c, np.ones((len(d), 1))]
    if fe: c.append(pd.get_dummies(d[fe], drop_first=True).to_numpy(float))
    return np.column_stack(c)

def fit(d, y, x, fe='state_gadm', cl=None, iv=None):
    """OLS, or two-stage least squares if iv = (endogenous, instrument). Robust HC1, or clustered by cl.
    Returns results for the variables in x."""
    d = d.dropna(subset=[y] + x + ([iv[1]] if iv else []) + [z for z in (fe, cl) if z])
    A = design(d, x, fe); Y = d[y].to_numpy(float); Z = A
    if iv: Z = A.copy(); Z[:, x.index(iv[0])] = d[iv[1]].to_numpy(float) - d[iv[1]].mean(); Z = Z @ np.linalg.lstsq(Z, A, rcond=None)[0]
    keep = np.linalg.matrix_rank(Z); B = np.linalg.pinv(Z.T @ Z); b = B @ Z.T @ Y; e = Y - A @ b; n = len(Y); S = Z * e[:, None]
    if cl:
        g = pd.factorize(d[cl])[0]; G = g.max() + 1
        S = np.column_stack([np.bincount(g, S[:, j], G) for j in range(S.shape[1])])
        V = B @ (S.T @ S) @ B * G / (G - 1) * (n - 1) / (n - keep); df = G - 1
    else: V = B @ (S.T @ S) @ B * n / (n - keep); df = n - keep; G = None
    q = len(x); f = np.r_[1., [v if v > 0 else 1. for v in d[x[1:]].std(ddof=0)]]; b = b[:q] / f; V = V[:q, :q] / np.outer(f, f); se = np.sqrt(np.diag(V)); c = stats.t.ppf(.975, df); p = 2 * stats.t.sf(abs(b / se), df)
    r = pd.DataFrame(dict(b=b, se=se, p=p, lo=b - c * se, hi=b + c * se), x); r.attrs = dict(n=n, G=G, V=V, df=df)
    r.attrs['r2'] = 1 - e @ e / ((Y - Y.mean()) ** 2).sum()
    return r

def wild(d, y, x, k, fe='state_gadm', cl='state_gadm', reps=9999, seed=11):
    """Wild cluster bootstrap p-value for x[k]: null imposed, Rademacher weights, symmetric."""
    d = d.dropna(subset=[y] + x + [cl]); A = design(d, x, fe); Y = d[y].to_numpy(float)
    g = pd.factorize(d[cl])[0]; G = g.max() + 1; j = x.index(k)
    B = np.linalg.pinv(A.T @ A); P = B @ A.T; R = np.delete(A, j, 1); f0 = R @ np.linalg.lstsq(R, Y, rcond=None)[0]; u0 = Y - f0
    w = A @ B[:, j]                                         # b_j = sum(w * y)
    def t(Ym):                                              # Ym: n x m
        b = w @ Ym; E = Ym - A @ (P @ Ym); s = np.zeros((G, Ym.shape[1])); np.add.at(s, g, w[:, None] * E)
        return b / np.sqrt((s ** 2).sum(0))
    t0 = t(Y[:, None])[0]; rng = np.random.default_rng(seed); n = 0
    for m in np.array_split(np.arange(reps), 10):
        W = rng.choice([-1., 1.], (G, len(m)))[g]; n += (abs(t(f0[:, None] + u0[:, None] * W)) >= abs(t0) - 1e-12).sum()
    return n / reps
