"""The planned checks P3 to P16. usage: python3 02_checks.py"""
from sample import *
L = []
def log(i, what, b=np.nan, se=np.nan, p=np.nan, n=np.nan, note=''): L.append(dict(id=i, what=what, b=b, se=se, p=p, n=n, note=note))
def one(i, what, r, k='inf', note=''): log(i, what, r.b[k], r.se[k], r.p[k], r.attrs['n'], note)
nw = lambda q, y='dk', X=C, L_=12: newey(q[y], q[list(X)], L_)[0]

base = nw(s); one('head', 'headline', base)
# P3
for k in (24, 36, 60): one('P3', f'Newey-West, {k} lags', nw(s, L_=k))
one('P3', 'equal-weighted cosine, 8 terms', cosine(s.dk, s[C])[0])
# P4 circular shifts
def shifts(y, X, t0, lag=12):
    n = len(y); T = np.array([newey(y, pd.DataFrame(np.roll(X.values, k, axis=0), X.index, X.columns), lag)[0].t['inf'] for k in range(12, n - 11)])
    return T, (np.abs(T) >= abs(t0)).mean()
T, p = shifts(s.dk, s[C], base.t['inf']); log('P4', 'circular shifts, share with a t-value as large', base.b['inf'], p=p, n=len(T), note=f'middle 95% of t: {np.quantile(T, .025):.2f} to {np.quantile(T, .975):.2f}')
# P5, P6
s['t'] = np.arange(len(s)) / 120; s['t2'] = s.t ** 2
one('P5', 'straight time trend', nw(s, X=C + ['t'])); one('P5', 'quadratic time trend', nw(s, X=C + ['t', 't2']))
D = s[['dk'] + C] - s[['dk'] + C].shift(12); one('P6', 'changes over 12 months', nw(D.dropna()))
# P7
Y = [(k, nw(s[s.index.year != k])) for k in range(1982, 2022)]
lo, hi = min(Y, key=lambda t: t[1].b['inf']), max(Y, key=lambda t: t[1].b['inf'])
one('P7', f'without one year, strongest ({lo[0]})', lo[1]); one('P7', f'without one year, weakest ({hi[0]})', hi[1]); log('P7', 'without one year, highest p', p=max(t[1].p['inf'] for t in Y), n=len(Y))
one('P7', 'without 2021', dict(Y)[2021]); one('P7', 'without 2008 and 2009', nw(s[~s.index.year.isin([2008, 2009])]))
# P8
for a, b in (('1982-03', '2001-12'), ('2002-01', '2021-11'), ('1982-03', '1992-12'), ('1993-01', '2007-12'), ('2008-01', '2021-11')): one('P8', f'{a} to {b}', nw(s.loc[a:b]))
# P9
wm = lambda q, c: q.groupby('m').apply(lambda g: np.average(g[c], weights=g.wt))
s['oth'] = wm(u, 'other_dk'); one('P9', 'other nine questions: share of "don\'t know"', nw(s, 'oth')); one('P9', 'headline with that share as a control', nw(s, X=C + ['oth'])); one('P9', 'that control in the headline', nw(s, X=C + ['oth']), 'oth')
# P10
v = d[d.PX1Q1.notna()]; s['all_dk'] = wm(v, 'anydk'); v2 = v.assign(z=100.0 * v.up); s['in_up'] = wm(v2, 'z')
one('P10', 'all people: "don\'t know" at any step of the price question', nw(s, 'all_dk')); one('P10', 'share of all who say "at the same rate"', nw(s, 'in_up'))
# P11
s['raw'] = u.groupby('m').dk.mean(); one('P11', 'without survey weights', nw(s, 'raw')); one('P11', 'months weighted by answers', newey(s.dk, s[C], 12, s.n)[0]); one('P11', 'months with 30 answers or more', nw(s[s.n >= 30])); log('P11', 'answers in a month, smallest and median', s.n.min(), s.n.median())
# P12
i1, sd1 = A.inf.shift(1), A.sd.shift(1); s['i1'], s['sd1'] = i1, sd1; q = s[['dk', 'i1', 'sd1', 'ur']].rename(columns={'i1': 'inf', 'sd1': 'sd'}); one('P12', 'inflation one month before', nw(q))
pc = 100 * (A.cpiu / A.cpiu.shift(12) - 1); q = s.assign(inf=pc, sd=pc.rolling(12).std()); one('P12', 'plain percent', nw(q))
# P13
c2, _ = dkraay(u.dk, u[Z], u.m, 12, u.wt); one('P13', 'column 2 of Table 2', c2)
import scipy.optimize as so
k = u[Z + ['dk']].notna().all(axis=1) & (u.wt > 0); y, X, w = (u.dk[k] / 100).values, np.column_stack([u.loc[k, Z], np.ones(k.sum())]), u.wt[k].values; w = w / w.mean(); b = np.zeros(X.shape[1])
for _ in range(30): pr = 1 / (1 + np.exp(-X @ b)); H = (X * (w * pr * (1 - pr))[:, None]).T @ X; b = b + np.linalg.solve(H, X.T @ (w * (y - pr)))
g = pd.DataFrame(X * (w * (y - pr))[:, None]).groupby(u.m[k].values).sum().values; G = lagsum(g, 11, lambda j: 1 - j / 12); V = np.linalg.inv(H) @ G @ np.linalg.inv(H); am = np.average(pr * (1 - pr), weights=w); grad = np.average((pr * (1 - pr) * (1 - 2 * pr))[:, None] * X * b[0], axis=0, weights=w); grad[0] += am
from scipy import stats
se = float(np.sqrt(grad @ V @ grad)); log('P13', 'logit, average effect', 100 * am * b[0], 100 * se, 2 * stats.norm.sf(abs(am * b[0] / se)), int(k.sum()))
def within(x, cols, g): return x[cols].astype(float) - x.groupby(g)[cols].transform(lambda c: np.average(c.astype(float), weights=x.loc[c.index, 'wt']))
q = u[u[Z + ['dk', 'birth']].notna().all(axis=1) & (u.wt > 0)]; q = q[q.groupby('birth').birth.transform('size') > 1]; W = within(q, Z + ['dk'], 'birth'); one('P13', 'fixed effect for each year of birth', dkraay(W.dk, W[Z], q.m, 12, q.wt)[0])
# P14
EA, EP = euro(); EP = EP.reset_index(drop=True)
def panel(q, how='dk'):
    X = pd.concat([q[C], pd.get_dummies(q.k).astype(float).iloc[:, 1:]], axis=1)
    return dkraay(q.dk, X, q.m, 12, q.w)[0] if how == 'dk' else cluster(q.dk, X, [q.k, q.m], q.w)[0]
one('P14', 'Euro area panel, as in the paper', panel(EP)); one('P14', 'Euro area panel, clustered by country and month', panel(EP, 'cl')); J = [(k, panel(EP[EP.k != k])) for k in EP.k.unique()]
lo, hi = min(J, key=lambda t: t[1].b['inf']), max(J, key=lambda t: t[1].b['inf']); one('P14', f'without one country, strongest ({lo[0]})', lo[1]); one('P14', f'without one country, weakest ({hi[0]})', hi[1])
yr = pd.PeriodIndex(EP.m).year; one('P14', 'Euro area panel without 1999 to 2002', panel(EP[~((yr >= 1999) & (yr <= 2002))])); one('P14', 'Euro area aggregate', nw(EA)); one('P14', 'Euro area aggregate without 1999 to 2002', nw(EA[~EA.index.year.isin(range(1999, 2003))]))
# P15
a, b2, r = stage1(s); one('P15', 'second measure, as in the paper', b2)
q = s.assign(r=r).dropna(subset=['r'])
for k in (24, 36): one('P15', f'second measure, {k} lags', nw(q, 'r', L_=k))
T, p = shifts(q.r, q[C], b2.t['inf']); log('P15', 'second measure, circular shifts', b2.b['inf'], p=p, n=len(T), note=f'middle 95% of t: {np.quantile(T, .025):.2f} to {np.quantile(T, .975):.2f}')
# P16
r, m = newey(s.dk, s[C]); V = r.attrs['V']
for lev in (2, 6):
    x = pd.Series({'inf': lev, 'sd': s.sd.mean(), 'ur': s.ur.mean(), 'const': 1.0})[r.index]; b_, e_ = x @ r.b, np.sqrt(x @ V @ x); log('P16', f'predicted share at {lev}% inflation', b_, e_, n=477, note=f'{b_ - 1.965 * e_:.1f} to {b_ + 1.965 * e_:.1f}')
for a_, b_ in ((-9, 2), (2, 3), (3, 4), (4, 99)):
    k = (s.inf >= a_) & (s.inf < b_); log('P16', f'mean share, inflation {a_} to {b_}', s.dk[k].mean(), n=int(k.sum()))
L = pd.DataFrame(L); L.to_csv(os.path.join(OUT, 'checks.csv'), index=False); pd.set_option('display.width', 220, 'display.max_colwidth', 80); print(L.round(4).to_string())
s[['dk', 'inf', 'sd', 'ur', 'oth', 'all_dk', 'in_up', 'n']].groupby(s.index.year).mean().round(3).to_csv(os.path.join(OUT, 'yearly.csv'), index_label='year')
