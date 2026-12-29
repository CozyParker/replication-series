"""Least squares with absorbed groups and robust standard errors, as in R's fixest."""
import numpy as np
import pandas as pd
from scipy import stats


def demean(M, g):
    g = pd.factorize(g)[0]
    n = np.bincount(g)
    M = np.asarray(M, float)
    if M.ndim == 1:
        return M - (np.bincount(g, M) / n)[g]
    return M - np.column_stack([np.bincount(g, M[:, j]) / n for j in range(M.shape[1])])[g]


def fit(y, X, g, hc3=False, weights=None):
    """Coefficients, robust standard errors, p-values. X: DataFrame. g: group to absorb."""
    names = list(X.columns)
    A, yy = demean(X.values, g), demean(np.asarray(y, float), g)
    keep = []                                           # drop columns without variation or that repeat others
    Q = np.zeros((len(A), 0))
    for j in range(A.shape[1]):
        v = A[:, j] - Q @ (Q.T @ A[:, j])
        v = v - Q @ (Q.T @ v)
        if np.linalg.norm(v) > 1e-8 * max(1, np.linalg.norm(X.values[:, j].astype(float))):
            keep.append(j); Q = np.column_stack([Q, v / np.linalg.norm(v)])
    A = A[:, keep]; names = [names[j] for j in keep]
    XtXi = np.linalg.inv(A.T @ A)
    b = XtXi @ A.T @ yy
    e = yy - A @ b
    n, k = len(A), A.shape[1] + len(np.unique(g))
    if hc3:
        cnt = pd.Series(np.asarray(g)).map(pd.Series(np.asarray(g)).value_counts()).values
        h = np.einsum('ij,jk,ik->i', A, XtXi, A) + 1 / cnt
        ok = h < 1 - 1e-9
        s = np.where(ok, e / np.where(ok, 1 - h, 1), 0); adj = 1
    else:
        s, adj = e, n / (n - k)
    V = adj * XtXi @ (A.T * s ** 2) @ A @ XtXi
    se = np.sqrt(np.diag(V))
    r = pd.DataFrame({'b': b, 'se': se, 'p': 2 * stats.t.sf(np.abs(b / se), n - k)}, index=names)
    r.attrs.update(V=pd.DataFrame(V, names, names), n=n, df=n - k)
    return r


def contrast(r, w):
    """Weighted sum of coefficients, w: dict."""
    w = pd.Series(w).reindex(r.index).fillna(0)
    b = float(w @ r.b); se = float(np.sqrt(w @ r.attrs['V'] @ w))
    return b, se, float(2 * stats.t.sf(abs(b / se), r.attrs['df']))


def holm(p):
    p = np.asarray(p); o = np.argsort(p); out = np.empty(len(p)); m = 0
    for i, j in enumerate(o):
        m = max(m, min(1, (len(p) - i) * p[j])); out[j] = m
    return out
