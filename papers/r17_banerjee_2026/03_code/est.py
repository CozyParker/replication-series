"""Weighted regressions with station and month effects, errors clustered by station (as Stata's areg)."""
import numpy as np, pandas as pd
from scipy import stats


def demean(M, w, codes):
    M = M.copy(); W = [np.bincount(c, w) for c in codes]
    for _ in range(2000):
        old = M.copy()
        for c, q in zip(codes, W):
            for j in range(M.shape[1]): M[:, j] -= (np.bincount(c, w * M[:, j], len(q)) / q)[c]
        if np.abs(M - old).max() < 1e-12: break
    return M


def reg(d, y, X, fe=('ps', 'month'), w='days', cl='ps', extra=None):
    """extra: further columns taken out (for example a characteristic times month effects); they count as controls."""
    d = d[d[y].notna() & d[X].notna().all(axis=1)]; w = d[w].values.astype(float) if w else np.ones(len(d)); w = w / w.mean()
    codes = [pd.factorize(d[f])[0] for f in fe]; A = d[X].astype(float).values; E = np.empty((len(d), 0)) if extra is None else np.column_stack([e.loc[d.index].values.astype(float) for e in extra])
    M = demean(np.column_stack([d[y].astype(float).values, A, E]), w, codes); sw = np.sqrt(w)[:, None]; Y, Z = M[:, 0], M[:, 1:]
    if E.shape[1]:                                    # drop control columns that add nothing
        q, r = np.linalg.qr(Z * sw); keep = np.abs(np.diag(r)) > 1e-8; keep[:A.shape[1]] = True; Z = Z[:, keep]
    B = np.linalg.pinv((Z * w[:, None]).T @ Z); b = B @ (Z * w[:, None]).T @ Y; e = Y - Z @ b; S = pd.DataFrame(Z * (w * e)[:, None]).groupby(pd.factorize(d[cl])[0]).sum().values
    n, g = len(d), len(S); k = Z.shape[1] + sum(c.max() + 1 for c in codes) - (len(codes) - 1); V = g / (g - 1) * (n - 1) / (n - k) * B @ S.T @ S @ B; p = A.shape[1]; se = np.sqrt(np.diag(V))[:p]
    ym = np.average(d[y], weights=w); r2 = 1 - (w * e ** 2).sum() / (w * (d[y].values - ym) ** 2).sum(); r = pd.DataFrame({'b': b[:p], 'se': se, 'p': 2 * stats.t.sf(abs(b[:p] / se), g - 1)}, X)
    r.attrs.update(n=n, g=g, r2a=1 - (1 - r2) * (n - 1) / (n - k), mean=d.loc[d.treatment == 0, y].mean(), V=V[:p, :p], df=g - 1); return r


def diff(r, a, b):
    i, j = r.index.get_loc(a), r.index.get_loc(b); V = r.attrs['V']; x = r.b[a] - r.b[b]; s = (V[i, i] + V[j, j] - 2 * V[i, j]) ** .5
    return x, s, 2 * stats.t.sf(abs(x / s), r.attrs['df'])
