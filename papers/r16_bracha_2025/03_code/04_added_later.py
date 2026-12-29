"""Looks added after the planned checks were seen."""
import importlib
from sample import *
T = importlib.import_module('03_theory')
L = []
def one(i, what, r, k='inf', note=''): L.append(dict(id=i, what=what, b=r.b[k], se=r.se[k], p=r.p[k], n=r.attrs['n'], note=note))
s['t'] = np.arange(len(s)) / 120; s['t2'] = s.t ** 2; EA, EP = euro(); EA['t'] = (EA.index.year * 12 + EA.index.month) / 120.; EA['t'] -= EA.t.min(); EA['t2'] = EA.t ** 2
# A1 the same hard tests for the Euro area
one('A1', 'Euro area aggregate, straight trend', newey(EA.dk, EA[C + ['t']])[0]); one('A1', 'Euro area aggregate, quadratic trend', newey(EA.dk, EA[C + ['t', 't2']])[0])
E12 = EA[['dk'] + C].reindex(pd.period_range(EA.index.min(), EA.index.max(), freq='M')); E12 = (E12 - E12.shift(12)).dropna(); one('A1', 'Euro area aggregate, changes over 12 months', newey(E12.dk, E12[C])[0])
one('A1', 'Euro area aggregate, 36 lags', newey(EA.dk, EA[C], 36)[0]); one('A1', 'Euro area aggregate, cosine, 8 terms', cosine(EA.dk, EA[C])[0])
q = EP.copy(); q['yr'] = pd.PeriodIndex(q.m).year; K = pd.get_dummies(q.k).astype(float).iloc[:, 1:]; Y = pd.get_dummies(q.yr.astype(str)).astype(float).iloc[:, 1:]; D = pd.concat([K, Y], axis=1)
one('A1', 'Euro area panel, fixed effect for each year', dkraay(q.dk, pd.concat([q[C], D], axis=1), q.m, 12, q.w)[0]); one('A1', 'the same, clustered by country and month', cluster(q.dk, pd.concat([q[C], D], axis=1), [q.k, q.m], q.w)[0])
Tk = pd.get_dummies(q.k).astype(float).mul((q.yr - 1997) / 10, axis=0).add_prefix('t_'); X = pd.concat([q[C], K, Tk], axis=1); one('A1', 'Euro area panel, own straight trend per country', dkraay(q.dk, X, q.m, 12, q.w)[0]); one('A1', 'own trend per country, clustered by country and month', cluster(q.dk, X, [q.k, q.m], q.w)[0])
# A2 United States, answers of single people
u['t'] = u.m.map(s.t).astype(float); u['t2'] = u.t ** 2; one('A2', 'single answers, straight trend', dkraay(u.dk, u[Z + ['t']], u.m, 12, u.wt)[0]); one('A2', 'single answers, quadratic trend', dkraay(u.dk, u[Z + ['t', 't2']], u.m, 12, u.wt)[0])
# A3 one step at 1993, A4 periods
s['early'] = (s.index < '1993-01').astype(float); r = newey(s.dk, s[C + ['early']])[0]; one('A3', 'with one step before 1993: inflation', r); one('A3', 'the step before 1993', r, 'early')
for a, b in (('1982-03', '1989-12'), ('1990-01', '1999-12'), ('2000-01', '2009-12'), ('2010-01', '2020-12'), ('2021-01', '2021-11')):
    k = s.loc[a:b]; L.append(dict(id='A4', what=f'mean share {a} to {b}', b=k.dk.mean(), n=len(k), note=f'mean inflation {k.inf.mean():.1f}, unemployment {k.ur.mean():.1f}'))
# A5 all people
v = d[d.PX1Q1.notna()]; s['all_dk'] = v.groupby('m').apply(lambda g: np.average(g.anydk, weights=g.wt)); one('A5', 'all people, straight trend', newey(s.all_dk, s[C + ['t']])[0]); one('A5', 'all people, quadratic trend', newey(s.all_dk, s[C + ['t', 't2']])[0]); one('A5', 'all people, from 2002', newey(s.all_dk.loc['2002-01':], s[C].loc['2002-01':])[0])
# A6 inflation now and inflation lived through, side by side, no month effect
u['lived'] = T.u.lived; k = u.lived.notna(); r = dkraay(u.dk[k], u.loc[k, Z], u.m, 12, u.wt[k])[0]; one('A6', 'inflation now, people with a known past', r); r = dkraay(u.dk[k], u.loc[k, Z + ['lived']], u.m, 12, u.wt[k])[0]; one('A6', 'inflation now, with inflation lived through', r); one('A6', 'inflation lived through, with inflation now', r, 'lived')
# A7 theory test, harder versions
r = T.run(u.assign(cohort2=(u.birth - 1950) ** 2 / 100, cohort3=(u.birth - 1950) ** 3 / 1e4), gs=('m', 'age'), age=False, extra=['cohort2', 'cohort3'])[0]; one('A7', 'year of birth squared and cubed added to T2', r, 'lived')
for a, b in (('1982-03', '1999-12'), ('2000-01', '2021-11')): one('A7', f'T1, {a} to {b}', T.run(u[(u.m >= a) & (u.m <= b)])[0], 'lived')
# A8 plain shares by group of birth, months with inflation below 2.5%, ages 40 to 64
for a, b in (('2000-01', '2009-12'), ('2010-01', '2021-11')):
    for lo, hi in ((1936, 1955), (1956, 1970), (1971, 1981)):
        k = (u.m >= a) & (u.m <= b) & u.birth.between(lo, hi) & u.age.between(40, 64) & (u.wt > 0)
        if k.sum() > 200: L.append(dict(id='A8', what=f'plain share {a} to {b}, aged 40 to 64, born {lo} to {hi}', b=np.average(u.dk[k], weights=u.wt[k]), n=int(k.sum())))
L = pd.DataFrame(L); L.to_csv(os.path.join(OUT, 'added_later.csv'), index=False); pd.set_option('display.width', 200, 'display.max_colwidth', 80); print(L.round(4).to_string()); print(s[['inf', 't', 'sd', 'ur', 'early']].corr().round(2))
