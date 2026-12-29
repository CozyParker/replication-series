"""Looks added after the results were seen, and the conversions used in the texts. None was planned."""
import numpy as np, pandas as pd
from data import *; from est import fit, wild, design
H = [X, POP] + GEO; d = load().dropna(subset=[Y] + H).copy(); o = []
def add(id, what, value): o.append(dict(id=id, what=what, value=value))
u = d[ST] == 'Uttar Pradesh'
add('A1', 'Bootstrap p without Uttar Pradesh', wild(d[~u], Y, H, X))
r = fit(d[u], Y, H, None); add('A2', 'Slope in Uttar Pradesh alone', r.b[X]); add('A2', '  robust p', r.p[X]); add('A2', '  districts', int(u.sum()))
r = fit(d, Y, H); c = fit(d, Y, H, ST, ST); sd = d[X].std()
add('A3', 'Standard deviation of exposure', sd)
for n, q in (('one standard deviation', sd), ('one battle 10 km from the centre', 1 / 11)):
    add('A3', f'Percent brighter for {n}', 100 * (np.exp(r.b[X] * q) - 1))
    add('A3', '  low end, clustered by state', 100 * (np.exp(c.lo[X] * q) - 1)); add('A3', '  high end, clustered by state', 100 * (np.exp(c.hi[X] * q) - 1))
la, lo = np.radians(d.latitude_gadm).to_numpy(), np.radians(d.longitude_gadm).to_numpy()
h = np.sin((la[:, None] - la) / 2) ** 2 + np.cos(la[:, None]) * np.cos(la) * np.sin((lo[:, None] - lo) / 2) ** 2; D = 12742 * np.arcsin(np.sqrt(np.clip(h, 0, 1)))
A = design(d, H[1:], ST); Q = np.linalg.qr(A)[0]; e0 = d[Y].to_numpy(); e0 = e0 - Q @ (Q.T @ e0); n, k = len(d), A.shape[1] + 1
def t(M): M = M - Q @ (Q.T @ M); s = (M ** 2).sum(0); b = e0 @ M / s; E = e0[:, None] - M * b; return b / np.sqrt((M ** 2 * E ** 2).sum(0) / s ** 2 * n / (n - k))
t0 = abs(t(d[[X]].to_numpy())[0])
for rg in (100, 200, 400, 600, 1000):
    tf = abs(t(np.linalg.cholesky(np.exp(-D / rg) + 1e-8 * np.eye(n)) @ np.random.default_rng(11).standard_normal((n, 2000))))
    add('A4', f'Fake maps, range {rg} km: share as strong as the real one', (tf >= t0).mean()); add('A4', f'Fake maps, range {rg} km: share past 1.96', (tf >= 1.96).mean())
q = pd.read_csv(OUT / 'one_state_out.csv'); add('A5', 'States whose removal lifts the state-clustered p above 0.05', int((q.p_state >= .05).sum()))
add('A5', 'Percent of the estimate lost without Uttar Pradesh', 100 * (1 - q.set_index('left_out').b['Uttar Pradesh'] / r.b[X]))
# after the first audit
w = d[d.lnlights.notna()]; r = fit(w, Y.replace('_001', ''), H); c = fit(w, Y.replace('_001', ''), H, ST, ST)
for n, v in (('Outcome ln(light), nothing added: estimate', r.b[X]), ('  robust standard error', r.se[X]), ('  robust p', r.p[X]), ('  p, clustered by state', c.p[X]), ('  bootstrap p', wild(w, Y.replace('_001', ''), H, X)), ('  districts', r.attrs['n'])): add('A6', n, v)
c = fit(d, X, ['instrument'] + H[1:], ST, ST); add('A7', 'First-stage F, clustered by state', (c.b['instrument'] / c.se['instrument']) ** 2); add('A7', 'Districts with instrument = 1', int(d.instrument.sum()))
k = pd.read_csv(OUT / 'checks.csv'); k = k[k['var'].str.startswith('Land') & ~k['var'].str.contains('1839|1946')]; add('A8', 'Largest robust p for old battles over all planned checks', max(k.p_robust.max(), q.p_robust.max()))
o = pd.DataFrame(o); o.round(5).to_csv(OUT / 'added_later.csv', index=False); print(o.to_string())
