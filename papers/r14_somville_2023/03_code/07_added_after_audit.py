"""Added after the first audit: what the paper's own figure says about the payment, and the weeks that hold no payment."""
from data import *; from est import *
d, s = load(); have = set(zip(d.hh, d.week)); d['prev'] = np.array([(a, b - 1) in have for a, b in zip(d.hh, d.week)]); d['net'] = d.wage - 150 * d.prev; d['x'] = np.arcsinh(d.net); d['y'] = np.arcsinh(d.exp_food); rows = []
add = lambda i, w, b, se=np.nan, p=np.nan, lo=np.nan, hi=np.nan, n=np.nan: rows.append(dict(id=i, what=w, b=b, se=se, p=p, lo=lo, hi=hi, n=n))
mh = lambda v: 100 * v.groupby(d.hh).mean().mean(); add('B1', 'share of weeks with a wage, mean over households, as recorded, percent', mh(d.wage > 0)); add('B1', 'the same without the payment, percent', mh(d.net > 0))
A = [rd(f) for f in ('administrative_data_full.dta', 'administrative_data_full_hh.dta')]; A = pd.concat([x[['hhn_long', 'balance', 'deposit_week']] for x in A]).groupby('hhn_long').max(); o = A.reindex(s[s['T'] == 1].hh[lambda v: v.isin(d.hh)]).fillna(0); add('B2', 'offered households', len(o)); add('B2', 'of these: ever a deposit or a balance in the bank records', int((o > 0).any(axis=1).sum()))
def fit(e, x): r = ols(e, e.y, np.column_stack([x, x * e['T']])); return r['b'][1], r['se'][1], r['p'][1], r['b'][1] - r['crit'] * r['se'][1], r['b'][1] + r['crit'] * r['se'][1], r['n']
q = d[~d.prev]; q = q[q.groupby('hh').hh.transform('size') > 1]                       # one week per household says nothing with household effects
add('B3', 'weeks without a payment', *fit(q, q.w)); z = q[q.exp_food > 0]; z = z[z.groupby('hh').hh.transform('size') > 1]; add('B3', 'the same, without weeks with no food spending', *fit(z, z.w)); add('B3', 'weeks with no food spending in this group', int((q.exp_food == 0).sum()))
h = q.copy(); h['y'] = np.arcsinh(h.exp_food / 100); add('B3', 'the same, in units of 100 rupees', *fit(h, np.arcsinh(h.wage / 100)))
Q = basis(q); D = redraw(d, 10000, 14)[d.index.get_indexer(q.index)]; v = q.w.to_numpy(); u = v - Q @ (Q.T @ v); QW = np.column_stack([Q, u / np.linalg.norm(u)]); yr = q.y.to_numpy(); yr = yr - QW @ (QW.T @ yr); Z = D * v[:, None]; Z -= QW @ (QW.T @ Z); st = (Z.T @ yr) / (Z ** 2).sum(0); b = rows[4]['b']; add('B3', 'new draws of the lot', b, p=((np.abs(st) >= abs(b)).sum() + 1) / 10001)
L = [fit(q[q.hh != k], q[q.hh != k].w) for k in q.hh.unique()]; add('B3', 'one household out: lowest', min(l[0] for l in L)); add('B3', 'one household out: highest', max(l[0] for l in L), p=max(l[2] for l in L))
T = d['T'].to_numpy(); f = d.prev.to_numpy(float); x = d.x.to_numpy(); X = np.column_stack([x, x * f, x * T * (1 - f), x * T * f, f, f * T]); r = ols(d, d.y, X)
for i, k in ((2, 'one model, payment out: weeks without a payment'), (3, 'one model, payment out: weeks after an interview')): add('B4', k, r['b'][i], r['se'][i], r['p'][i])
add('B4', 'the two differ', *lin(r, [0, 0, 1, -1, 0, 0]))
wk = d.week.to_numpy() / 10; r = ols(d, d.y, np.column_stack([x, x * T, x * wk, x * T * wk, T * wk])); add('B5', 'theory test T1 with the payment taken out', r['b'][3], r['se'][3], r['p'][3]); add('B5', 'smallest change it could find', 2.8 * r['se'][3])
add('B6', 'mean of food, not offered, scale of the paper', d.y[T == 0].mean()); add('B6', 'mean of total spending, not offered', np.arcsinh(d.exp_tot)[T == 0].mean()); add('B6', 'interviews per household', len(d) / d.hh.nunique())
z7 = d[d.exp_food == 0].groupby('hh').size(); add('B7', 'weeks with no food spending: share that falls in one household', z7.max() / z7.sum()); add('B7', 'all households: weeks with no food spending', int((d.exp_food == 0).sum()))
t = pd.DataFrame(rows); t.to_csv(OUT / 'added_after_audit.csv', index=False); pd.set_option('display.width', 200); print(t.round(4).to_string())
