"""T1 to T7: does the effect grow with time?"""
from data import *; from est import *
d, s = load(); Q = basis(d); T = d['T'].to_numpy(); w = d.w.to_numpy(); k = d.week.to_numpy() / 10; rows = []


def full(e, y, Qe=None): t, a, kk = e['T'], e.w, e.week / 10; return ols(e, y, np.column_stack([a * t * kk, a, a * t, a * kk, t * kk]), Q=Qe)


def put(i, nm, r, j=0): rows.append(dict(id=i, test=nm, b=r['b'][j], se=r['se'][j], p=r['p'][j], n=r['n'], smallest=2.8 * r['se'][j])); return r


y = np.arcsinh(d.exp_food).to_numpy(); r1 = put('T1', 'Wage x offered x week/10, food', full(d, y, Q)); print('wage x offered at week 0:', r1['b'][2], r1['se'][2])
D = redraw(d, 10000, 14); B = np.column_stack([w, w * k]); B -= Q @ (Q.T @ B); yy = y - Q @ (Q.T @ y); st = np.empty(10000)
for j in range(10000):
    t = D[:, j]; X = np.column_stack([w * t * k, w * t, t * k]); X -= Q @ (Q.T @ X); X = np.column_stack([X, B]); st[j] = np.linalg.solve(X.T @ X, X.T @ yy)[0]
c = int((np.abs(st) >= abs(r1['b'][0]) - 1e-12).sum()); rows.append(dict(id='T2', test=f'New draws: {c} of 10,000 as large', b=r1['b'][0], p=(c + 1) / 10001))
for a, b in ((1, 6), (7, 13), (21, 24)): m = d.week.between(a, b); e = d[m]; e = e[e.groupby('hh').hh.transform('size') > 1]; r = ols(e, np.arcsinh(e.exp_food), np.column_stack([e.w, e.w * e['T']])); put('T3', f'Weeks {a} to {b}, wage x offered', r, 1); put('T3', f'Weeks {a} to {b}, not offered', r, 0)
o = d[d['T'] == 1]; g = o.groupby('week').balance.agg(['mean', 'median', lambda v: (v > 0).mean(), 'size']); g.columns = ['mean', 'median', 'share_above_zero', 'n']; g.to_csv(OUT / 'balance_by_week.csv')
for v in ('exp_tot', 'kj_food'): put('T5', f'T1 for {v}', full(d, np.arcsinh(d[v]), Q))
mw = d.groupby('hh').w.transform('mean'); up = np.maximum(d.w - mw, 0); dn = np.minimum(d.w - mw, 0); r = ols(d, y, np.column_stack([up, up * T, dn, dn * T]), Q=Q)
for j, nm in enumerate(('Good weeks, not offered', 'Good weeks, x offered', 'Bad weeks, not offered', 'Bad weeks, x offered')): put('T6', nm, r, j)
one = []
for v in sorted(d.village.unique()): e = d[d.village != v]; r = full(e, np.arcsinh(e.exp_food)); one.append(dict(village=v, b=r['b'][0], p=r['p'][0]))
one = pd.DataFrame(one); one.to_csv(OUT / 'theory_one_out.csv', index=False); rows.append(dict(id='T7', test=f'One village out: {one.b.min():.4f} to {one.b.max():.4f}, smallest p {one.p.min():.3f}', b=one.b.mean()))
t = pd.DataFrame(rows); t.to_csv(OUT / 'theory.csv', index=False); print(t.round(4).to_string()); print(g.round(2))
