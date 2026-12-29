"""Looks added because the audit asked for them (AUDIT_r16.md, points A1 to A4, A7, B1 to B4). Own code."""
import importlib
from sample import *
T = importlib.import_module('03_theory')
L = []
def log(i, what, b=np.nan, se=np.nan, p=np.nan, n=np.nan, note=''): L.append(dict(id=i, what=what, b=b, se=se, p=p, n=n, note=note))
def one(i, what, r, k='inf', note=''): log(i, what, r.b[k], r.se[k], r.p[k], r.attrs['n'], note)
s['t'] = np.arange(len(s)) / 120; s['t2'] = s.t ** 2; EA, EP = euro()
# B1 more periods
for a, b in (('1984-01', '1993-12'), ('1986-01', '1995-12'), ('1982-03', '1996-12'), ('1990-01', '1999-12'), ('1993-01', '2021-11'), ('1993-01', '2002-12')): one('B1', f'{a} to {b}', newey(s.dk.loc[a:b], s[C].loc[a:b])[0])
one('B1', '1982-03 to 2007-12, as in the 2022 working paper', newey(s.dk.loc[:'2007-12'], s[C].loc[:'2007-12'])[0]); one('B1', 'without inflation above 5%, as in the 2022 working paper', newey(s.dk[s.inf <= 5], s[C][s.inf <= 5])[0])
# B2 only the points of inflation above a threshold count (the authors' 2019 idea)
for h in (3, 4):
    s['over'] = (s.inf - h).clip(lower=0); K = ['over', 'sd', 'ur']
    for nm, x in (('as in the paper', []), ('straight trend', ['t']), ('curved trend', ['t', 't2'])): one('B2', f'points above {h}%, {nm}', newey(s.dk, s[K + x])[0], 'over')
# B3 one step, every January from 1985 to 2005
fits = {}
for y in range(1985, 2006):
    s['step'] = (s.index < f'{y}-01').astype(float); r, m = newey(s.dk, s[C + ['step']]); fits[y] = (m['e'] ** 2).sum(); one('B3', f'inflation, with one step in January {y}', r, note=f'share of variation left {fits[y] / ((s.dk - s.dk.mean()) ** 2).sum():.3f}')
log('B3', 'year of the step that fits best', min(fits, key=fits.get))
# B4 only the average of inflation lived through in each month
u['lived'] = T.u.lived; k = u.lived.notna() & (u.wt > 0); a = u[k].groupby('m').apply(lambda g: np.average(g.lived, weights=g.wt)); u['lived_month'] = u.m.map(a).astype(float)
tot = np.average((u.lived[k] - np.average(u.lived[k], weights=u.wt[k])) ** 2, weights=u.wt[k]); wit = np.average((u.lived[k] - u.lived_month[k]) ** 2, weights=u.wt[k])
log('B4', 'share of inflation lived through that lies between months', 1 - wit / tot); log('B4', 'its monthly average, correlation with time', np.corrcoef(a.reindex(s.index), s.t)[0, 1])
r = dkraay(u.dk[k], u.loc[k, Z + ['lived_month']], u.m, 12, u.wt[k])[0]; one('B4', 'inflation now, with only the monthly average of inflation lived through', r)
# B5 false price histories: the 12-month rates since 1914 moved along by 3, 5, 7 ... years
true = T.I.copy(); x = T.u[T.u.birth >= 1914].dropna(subset=['age'])
def shifts(gs, age, step):
    t0 = T.run(T.u, gs=gs, age=age)[0].t['lived']; R = []
    for q in range(36, len(true) - 35, step):
        T.I = pd.Series(np.roll(true.values, q), true.index); R.append(T.run(T.u.assign(false=T.lived(x, 2).reindex(T.u.index)), e='false', gs=gs, age=age)[0].t['false'])
    T.I = true; R = np.array(R); return (abs(R) >= abs(t0)).mean(), (R <= t0).mean(), len(R)
for nm, z in (('T1', (('m',), True, 24)), ('T2', (('m', 'age'), False, 48))):
    p, neg, n = shifts(*z); log('B5', f'{nm}: false histories with a t-value as large', p=p, n=n); log('B5', f'{nm}: as large and below zero', p=neg, n=n)
# B6 size of the group as a control
v = d[d.PX1Q1.notna()]; s['size'] = v.groupby('m').apply(lambda g: np.average(100. * g.up, weights=g.wt)); one('B6', 'headline, with the size of the group as a control', newey(s.dk, s[C + ['size']])[0])
# B7 T5: is the difference clear? (every control may differ between the two groups of months)
q = T.u.copy(); q['low'] = (q['inf'] < 2.5).astype(float); q['lived_low'] = q.lived * q.low; ex = ['lived_low']
for c, f in (('age1', q.age / 10), ('age2', q.age ** 2 / 100), ('inc', q.income / 1e4), ('female', q.female), ('college', q.college)): q[c + '_low'] = f * q.low; ex.append(c + '_low')
one('B7', 'T5: low-inflation months against the others, difference', T.run(q, extra=ex)[0], 'lived_low')
# B8 Euro area
for a, b in (('1998-01', '2009-12'), ('2010-01', '2021-12')): one('B8', f'Euro area aggregate, {a} to {b}', newey(EA.dk.loc[a:b], EA[C].loc[a:b])[0])
E = EA.dropna(); t0 = newey(E.dk, E[C])[0].t['inf']; R = np.array([newey(E.dk, pd.DataFrame(np.roll(E[C].values, j, axis=0), E.index, C))[0].t['inf'] for j in range(12, len(E) - 11)]); log('B8', 'Euro area aggregate, circular shifts', p=(abs(R) >= abs(t0)).mean(), n=len(R))
cp = {c: cluster(g.dk, pd.concat([g[C], pd.get_dummies(g.k).astype(float).iloc[:, 1:]], axis=1), [g.k, g.m], g.w)[0].p['inf'] for c, g in ((c, EP[EP.k != c]) for c in EP.k.unique())}
log('B8', 'panel without one country, clustered: number of countries with p above 0.05', sum(z > .05 for z in cp.values()), n=len(cp)); w = max(cp, key=cp.get); log('B8', f'highest, without {w}', p=cp[w])
log('B8', 'mean share, Euro area', E.dk.mean()); log('B8', 'mean share, United States', s.dk.mean())
log('B8', 'headline as a share of the mean, Euro area, %', 100 * newey(E.dk, E[C])[0].b['inf'] / E.dk.mean()); log('B8', 'headline as a share of the mean, United States, %', 100 * newey(s.dk, s[C])[0].b['inf'] / s.dk.mean())
L = pd.DataFrame(L); L.to_csv(os.path.join(OUT, 'after_audit.csv'), index=False); pd.set_option('display.width', 200, 'display.max_colwidth', 80); print(L.round(4).to_string())
