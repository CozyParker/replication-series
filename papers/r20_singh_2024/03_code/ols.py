"""Least squares with clustered standard errors as Stata's reghdfe (one absorbed effect, groups of one dropped)."""
import numpy as np, pandas as pd
from scipy import stats
def fit(d, y, X, cl, fe=None):
    X = [X] if isinstance(X, str) else list(X); s = d[list(dict.fromkeys([y]+X+[cl]+([fe] if fe else [])))].dropna()
    if fe: s = s[s.groupby(fe)[y].transform('size') > 1]
    Y = s[y].astype(float); A = s[X].astype(float); my, ma = Y.mean(), A.mean(); nested = True
    if fe:
        g = s[fe]; k_fe = g.nunique(); nested = (s.groupby(fe)[cl].nunique() == 1).all() and (s.groupby(cl)[fe].nunique() == 1).all()
        nested = (s.groupby(cl)[fe].nunique() == 1).all() and s[fe].nunique() == s[cl].nunique()
        yw = Y-Y.groupby(g).transform('mean')+my; Aw = A-A.groupby(g).transform('mean')+ma
    else: yw, Aw, k_fe = Y, A, 1
    M = np.column_stack([np.ones(len(s)), Aw]); B = np.linalg.inv(M.T@M); b = B@(M.T@yw.values); e = yw.values-M@b
    S = pd.DataFrame(M*e[:, None]).groupby(s[cl].values).sum().values; G = len(S); n = len(s); k = len(X)+k_fe
    V = B@(S.T@S)@B*G/(G-1)*(n-1)/(n-k); se = np.sqrt(np.diag(V)); r2 = 1-(e**2).sum()/((Y-my)**2).sum()
    T = pd.DataFrame({'b': b, 'se': se}, index=['const']+X); T['p'] = 2*stats.t.sf(abs(T.b/T.se), G-1); q = stats.t.ppf(.975, G-1); T['lo'] = T.b-q*T.se; T['hi'] = T.b+q*T.se
    return dict(t=T, n=n, r2=r2, G=G, V=pd.DataFrame(V, T.index, T.index))
