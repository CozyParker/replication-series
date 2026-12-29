"""Second software and hand-built checks. python tests/test_all.py with R11_RAW set."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / '03_code'))
import numpy as np, pandas as pd, statsmodels.formula.api as smf
from data import *; from est import fit, wild, design
H = [X, POP] + GEO; d = load().dropna(subset=[Y] + H).copy(); f = lambda y, x: smf.ols(y + '~' + '+'.join(x) + '+C(state_gadm)', d)
a = fit(d, Y, H); m = f(Y, H).fit(cov_type='HC1', use_t=True); assert np.allclose([a.b[X], a.se[X], a.p[X]], [m.params[X], m.bse[X], m.pvalues[X]], rtol=1e-4); print('headline ok')
g = pd.factorize(d[ST])[0]; a = fit(d, Y, H, ST, ST); m = f(Y, H).fit(cov_type='cluster', cov_kwds=dict(groups=g), use_t=True); print(a.se[X], m.bse[X]); assert abs(a.se[X] / m.bse[X] - 1) < 1e-4
s = d.dropna(subset=['indirect']).copy(); s['product'] = s[X] * s.indirect; x = [X, 'product', 'indirect'] + H[1:]; a = fit(s, Y, x, ST, ST)
m = smf.ols(Y + '~' + '+'.join(x) + '+C(state_gadm)', s).fit(cov_type='cluster', cov_kwds=dict(groups=pd.factorize(s[ST])[0]), use_t=True); assert np.allclose([a.b['product'], a.se['product']], [m.params['product'], m.bse['product']], rtol=1e-4); print('T1 ok')
# instrument, by hand in two steps
z = pd.get_dummies(d[ST], drop_first=True).to_numpy(float); W = np.column_stack([d[H[1:]], np.ones(len(d)), z]); xh = np.column_stack([W, d.instrument]); xh = xh @ np.linalg.lstsq(xh, d[X].to_numpy(), rcond=None)[0]
b = np.linalg.lstsq(np.column_stack([xh, W]), d[Y].to_numpy(), rcond=None)[0][0]; assert abs(b - fit(d, Y, H, ST, iv=(X, 'instrument')).b[X]) < 1e-6; print('IV ok')
# bootstrap: slow loop, other seed, full re-estimation
A = design(d, H, ST); y = d[Y].to_numpy(); G = g.max() + 1; B = np.linalg.pinv(A.T @ A)
def t(y): bb = B @ A.T @ y; S = A * (y - A @ bb)[:, None]; C = np.array([S[g == i].sum(0) for i in range(G)]); return bb[0] / np.sqrt((B @ C.T @ C @ B)[0, 0])
R = A[:, 1:]; f0 = R @ np.linalg.lstsq(R, y, rcond=None)[0]; u = y - f0; rng = np.random.default_rng(5); t0 = abs(t(y)); p = np.mean([abs(t(f0 + u * rng.choice([-1, 1], G)[g])) >= t0 for _ in range(3000)]); print('bootstrap p, slow version', p); assert abs(p - wild(d, Y, H, X)) < .025
print('all passed')
