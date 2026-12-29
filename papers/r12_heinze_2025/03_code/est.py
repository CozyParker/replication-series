"""Estimators for 01_identification.md. Written by Claude (AI); original code, not the authors'."""
import numpy as np, pandas as pd
from scipy import stats

def gap(y, q, extra_division=False):
    """Mean(q=1) - mean(q=0), Neyman standard error, Welch degrees of freedom.
    extra_division repeats the authors' formula for council averages, which divides the variances by n twice."""
    ok = y.notna() & q.notna(); a, b = y[ok & (q == 1)].to_numpy(float), y[ok & (q == 0)].to_numpy(float)
    va, vb, na, nb = a.var(ddof=1) / len(a), b.var(ddof=1) / len(b), len(a), len(b); se = np.sqrt(va + vb)
    k = (na, nb) if extra_division else (1, 1); u, v = va / k[0], vb / k[1]
    df = (u + v) ** 2 / ((va / na if extra_division else va) ** 2 / (na - 1) + (vb / nb if extra_division else vb) ** 2 / (nb - 1))
    d = a.mean() - b.mean(); c = stats.t.ppf(.975, df)
    return dict(quota=a.mean(), other=b.mean(), b=d, se=se, lo=d - c * se, hi=d + c * se, p=2 * stats.t.sf(abs(d / se), df), df=df, n=na + nb)

def ols(d, y, x, fe=None, cl=None):
    """OLS with HC2 standard errors, or clustered by cl (HC1-type factor). Returns a table for x."""
    d = d.dropna(subset=[y] + x); A = [d[x].to_numpy(float), np.ones((len(d), 1))]
    if fe: A.append(pd.get_dummies(d[fe], drop_first=True).to_numpy(float))
    A = np.column_stack(A); Y = d[y].to_numpy(float); B = np.linalg.pinv(A.T @ A); b = B @ A.T @ Y; e = Y - A @ b; n, k = len(Y), np.linalg.matrix_rank(A)
    if cl:
        S = pd.DataFrame(A * e[:, None]).groupby(d[cl].to_numpy()).sum().to_numpy(); G = len(S)
        V = B @ S.T @ S @ B * G / (G - 1) * (n - 1) / (n - k); df = G - 1
    else:
        h = np.einsum('ij,jk,ik->i', A, B, A); w = e ** 2 / np.clip(1 - h, 1e-9, None); V = B @ (A.T * w) @ A @ B; df = n - k
    q = len(x); se = np.sqrt(np.diag(V))[:q]; c = stats.t.ppf(.975, df); b = b[:q]
    r = pd.DataFrame(dict(b=b, se=se, lo=b - c * se, hi=b + c * se, p=2 * stats.t.sf(abs(b / se), df)), x); r['n'] = n; return r

def redraw(q, cell, reps, rng):
    """reps re-draws of q inside cells, keeping the number of ones per cell. Matrix units x reps."""
    q = np.asarray(q); out = np.empty((len(q), reps), np.int8)
    for c in np.unique(cell):
        i = np.where(cell == c)[0]; out[i] = np.take_along_axis(np.repeat(q[i][:, None], reps, 1), rng.random((len(i), reps)).argsort(0), 0)
    return out

def holm(p):
    p = np.asarray(p, float); o = p.argsort(); a = np.maximum.accumulate((len(p) - np.arange(len(p))) * p[o]); r = np.empty_like(p); r[o] = np.minimum(a, 1); return r
def bh(p):
    p = np.asarray(p, float); o = p.argsort(); m = len(p); a = np.minimum.accumulate((p[o] * m / np.arange(1, m + 1))[::-1])[::-1]; r = np.empty_like(p); r[o] = np.minimum(a, 1); return r
