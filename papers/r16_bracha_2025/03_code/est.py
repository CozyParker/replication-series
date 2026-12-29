"""Least squares with Newey-West, Driscoll-Kraay and clustered standard errors."""
import numpy as np
import pandas as pd
from scipy import stats


def ols(y, X, w=None):
    X = X.assign(const=1.0) if 'const' not in X else X
    k = np.isfinite(y.astype(float)) & np.isfinite(X.astype(float)).all(axis=1)
    if w is not None: k &= w > 0
    y, X = y[k].astype(float), X[k].astype(float); w = np.ones(len(y)) if w is None else np.asarray(w[k], float)
    w = w / w.mean(); A = X.values; XtXi = np.linalg.inv((A * w[:, None]).T @ A); b = XtXi @ (A * w[:, None]).T @ y.values
    e = y.values - A @ b; ym = np.average(y, weights=w); n, p = A.shape
    r2 = 1 - (w * e ** 2).sum() / (w * (y.values - ym) ** 2).sum()
    return dict(b=pd.Series(b, X.columns), e=pd.Series(e, X.index), S=A * (w * e)[:, None], B=XtXi, n=n, k=p, r2a=1 - (1 - r2) * (n - 1) / (n - p), X=X, w=w)


def table(m, V, df):
    se = np.sqrt(np.clip(np.diag(V), 0, None))      # a constant after taking out group means has no error of its own
    with np.errstate(divide='ignore', invalid='ignore'): t = m['b'].values / se
    r = pd.DataFrame({'b': m['b'], 'se': se, 't': t, 'p': 2 * stats.t.sf(abs(t), df)}); r.attrs.update(n=m['n'], r2a=m['r2a'], V=pd.DataFrame(V, r.index, r.index), df=df); return r


def lagsum(S, L, weight, when=None):
    """when: month numbers; months that are missing then count as gaps, not as neighbours."""
    if when is not None:
        when = np.asarray(when) - min(when); F = np.zeros((max(when) + 1, S.shape[1])); F[when] = S; S = F
    G = S.T @ S
    for j in range(1, L + 1):
        g = S[j:].T @ S[:-j]; G = G + weight(j) * (g + g.T)
    return G


def newey(y, X, L=12, w=None):
    """As Stata's newey: Bartlett weights 1 - j/(L+1), factor n/(n-k). The index must be months; gaps stay gaps."""
    m = ols(y, X, w); G = lagsum(m['S'], L, lambda j: 1 - j / (L + 1), [p.ordinal for p in m['X'].index]); n, k = m['n'], m['k']
    return table(m, n / (n - k) * m['B'] @ G @ m['B'], n - k), m


def dkraay(y, X, month, bw=12, w=None):
    """Driscoll-Kraay as in the authors' ivreghdfe call: scores summed within a month, Bartlett weights 1 - j/bw, no small-sample factor."""
    m = ols(y, X, w); g = pd.DataFrame(m['S'], m['X'].index).groupby(np.asarray(month.loc[m['X'].index] if isinstance(month, pd.Series) else month)).sum()
    T = len(g); G = lagsum(g.values, bw - 1, lambda j: 1 - j / bw); n, k = m['n'], m['k']
    return table(m, m['B'] @ G @ m['B'], T - 1), m


def cluster(y, X, groups, w=None):
    """One- or two-way clustered errors (groups: list of arrays aligned with the rows of X)."""
    m = ols(y, X, w); S = m['S']; n, k = m['n'], m['k']; idx = m['X'].index; gs = [pd.Series(np.asarray(g), X.index).loc[idx].values for g in groups]
    def meat(c):
        h = pd.DataFrame(S).groupby(c).sum().values; q = len(h); return q / (q - 1) * h.T @ h, q
    if len(gs) == 1: G, q = meat(gs[0])
    else:
        a, qa = meat(gs[0]); b, qb = meat(gs[1]); both, _ = meat(pd.factorize(pd.MultiIndex.from_arrays(gs))[0]); G, q = a + b - both, min(qa, qb)
    return table(m, (n - 1) / (n - k) * m['B'] @ G @ m['B'], q - 1), m


def cosine(y, X, q=8, w=None):
    """Equal-weighted cosine errors with q terms and t(q) (Lazarus, Lewis, Stock and Watson 2018): cautious for slow series."""
    m = ols(y, X, w); S = m['S']; T = len(S); t = np.arange(1, T + 1)
    L = np.array([np.sqrt(2 / T) * np.cos(np.pi * j * (t - .5) / T) @ S for j in range(1, q + 1)]); G = T * (L.T @ L) / q
    return table(m, m['B'] @ G @ m['B'], q), m
