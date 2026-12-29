"""Fuzzy regression discontinuity by weighted two-stage least squares."""
import numpy as np, pandas as pd

def _within(M, g, w):
    """Remove weighted group means (fixed effects)."""
    sw = np.bincount(g, w)
    out = np.empty_like(M)
    for k in range(M.shape[1]):
        out[:, k] = M[:, k] - (np.bincount(g, w * M[:, k]) / sw)[g]
    return out

def iv(d, y, endog, instr, exog, fe, w, cluster=None):
    """2SLS. endog == instr gives OLS. SE: HC0 (Stata ivregress robust) or clustered."""
    cols = list(dict.fromkeys([y, *endog, *instr, *exog, fe, w] + ([cluster] if cluster else [])))
    s = d[cols].dropna(); s = s[s[w] > 0]
    g = pd.factorize(s[fe])[0]; wt = s[w].to_numpy(float)
    f = lambda c: _within(s[c].to_numpy(float), g, wt) * np.sqrt(wt)[:, None]
    Y, X, Z = f([y])[:, 0], f([*endog, *exog]), f([*instr, *exog])
    Xh = Z @ np.linalg.lstsq(Z, X, rcond=None)[0]
    A = np.linalg.pinv(Xh.T @ Xh); b = A @ Xh.T @ Y; e = Y - X @ b
    sc = Xh * e[:, None]; n, k = X.shape; G = g.max() + 1
    if cluster:
        c = pd.factorize(s[cluster])[0]; m = c.max() + 1
        S = np.column_stack([np.bincount(c, sc[:, j], m) for j in range(k)])
        V = A @ (S.T @ S) @ A * m / (m - 1)
    else:
        V = A @ (sc.T @ sc) @ A
        if list(endog) == list(instr): V *= n / (n - k - G)
    se = np.sqrt(np.diag(V))
    return pd.DataFrame({'b': b, 'se': se}, index=[*endog, *exog]).assign(n=n)

def anderson_rubin(d, y, endog, instr, exog, fe, w, grid=np.linspace(-1, 1, 401)):
    """95% interval that stays valid with a weak first stage."""
    keep = []
    for b0 in grid:
        t = d.assign(_y=d[y] - b0 * d[endog]); r = iv(t, '_y', [instr], [instr], exog, fe, w)
        if abs(r.b.iloc[0] / r.se.iloc[0]) < 1.96: keep.append(b0)
    return (min(keep), max(keep)) if keep else (np.nan, np.nan)
