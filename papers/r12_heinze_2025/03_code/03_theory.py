from data import *; from est import *
g, n = load(); g['prod'] = g[Q] * g[PREV]; g['terms_prod'] = g[Q] * g.number_terms_reservations_women; R = []
def add(i, w, r, k): R.append(dict(id=i, what=w, **{c: r.loc[k, c] for c in ('b','se','lo','hi','p','n')}))
t1 = ols(g, 'index', ['prod', Q, PREV], 'block')
for k, w in (('prod', 'quota now x earlier quota'), (Q, 'quota now, no earlier quota'), (PREV, 'earlier quota, no quota now')): add('T1', w, t1, k)
g['q0'] = g[Q] * (1 - g[PREV]); t3 = ols(g, 'index', ['prod', 'q0', PREV], 'block'); add('T3', 'gap where the previous term was not reserved', t3, 'q0'); add('T3', 'gap where the previous term was reserved', t3, 'prod')
rng = np.random.default_rng(12); cell = (g.block * 10 + g[PREV]).to_numpy(); M = redraw(g[Q], cell, 10000, rng).astype(float)
b0 = ols(g, 'index', [Q, PREV], 'block').loc[Q, 'b']; y0 = (g['index'] - b0 * g[Q]).to_numpy(); prev = g[PREV].to_numpy(float)[:, None]
F = np.column_stack([np.ones(len(g)), prev[:, 0], pd.get_dummies(g.block, drop_first=True).to_numpy(float)]); H = F @ np.linalg.pinv(F.T @ F) @ F.T
def tprod(q, y):
    """t statistic (plain) of the product, for each column of q; y a vector per column."""
    a = q - H @ q; z = q * prev; c = z - H @ z; u = y - H @ y
    aa, cc, ac, ay, cy = (a*a).sum(0), (c*c).sum(0), (a*c).sum(0), (a*u).sum(0), (c*u).sum(0); det = aa*cc - ac**2; bz = (aa*cy - ac*ay) / det; bq = (cc*ay - ac*cy) / det
    e = u - a*bq - c*bz; return bz / np.sqrt((e**2).sum(0) / (len(g) - F.shape[1] - 2) * aa / det)
real = tprod(g[[Q]].to_numpy(float), g[['index']].to_numpy())[0]; f = tprod(M, y0[:, None] + b0 * M)
R.append(dict(id='T2', what='randomisation test of the product', b=t1.loc['prod', 'b'], p=(1 + (abs(f) >= abs(real)).sum()) / 10001, n=len(g)))
p4 = [ols(g, y, ['prod', Q, PREV], 'block') for y in Y]; h = holm([r.loc['prod', 'p'] for r in p4])
for y, r, x in zip(Y, p4, h): add('T4', NAMES[y], r, 'prod'); R[-1]['holm'] = x
t5 = ols(g, 'index', ['terms_prod', Q, 'number_terms_reservations_women'], 'block'); add('T5', 'quota now x terms ever reserved', t5, 'terms_prod')
L = [dict(out=u, **ols(g[g.block != u], 'index', ['prod', Q, PREV], 'block').loc['prod', ['b', 'p']]) for u in sorted(g.block.unique())]; L = pd.DataFrame(L); L.to_csv(OUT / 'theory_one_out.csv', index=False)
R.append(dict(id='T6', what='one block out: smallest product', b=L.b.min(), n=19)); R.append(dict(id='T6', what='one block out: largest product', b=L.b.max(), n=19)); R.append(dict(id='power', what='smallest product found with 80% power', b=2.8 * t1.loc['prod', 'se']))
pd.DataFrame(R).to_csv(OUT / 'theory.csv', index=False); print(pd.DataFrame(R).round(4).to_string()); print(L.round(3).T.to_string())
