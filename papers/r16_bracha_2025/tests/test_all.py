"""Second software, a slow version, and the authors' own data build. python tests/test_all.py, with R16_SOURCE and R16_CPI set. Needs statsmodels."""
import sys, pathlib, importlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / '03_code'))
import statsmodels.api as sm
from sample import *
T = importlib.import_module('03_theory'); near = lambda a, b, t=1e-6: np.testing.assert_allclose(a, b, rtol=t)
# 1. data build against the authors' files
f = pd.read_stata(SRC + '/data_clean/MSC_indiv_data_all.dta', convert_categoricals=False); f = f[f.caseid.notna()].set_index('caseid'); x = d.set_index('CASEID').loc[f.index]
assert len(f) == len(d) and (x.up.values == (f.samerateup == 1).values).all() and np.array_equal((x.dk / 100).fillna(-1).values, f.samerateup_dk.fillna(-1).values)
for a, b in (('age', 'age'), ('birth', 'birthy'), ('income', 'income'), ('female', 'female'), ('college', 'college')): assert np.array_equal(x[a].fillna(-9).values.astype(float), f[b].fillna(-9).values.astype(float)), a
print('data build equal, person by person:', len(f))
# 2. statsmodels
q = sm.OLS(s.dk.values, sm.add_constant(s[C].values)).fit(cov_type='HAC', cov_kwds=dict(maxlags=12, use_correction=True)); r = newey(s.dk, s[C])[0]; near([q.params[1], q.bse[1]], [r.b['inf'], r.se['inf']]); print('Newey-West ok')
s['t'] = np.arange(len(s)) / 120; s['t2'] = s.t ** 2; X = s[C + ['t', 't2']]; q = sm.OLS(s.dk.values, sm.add_constant(X.values)).fit(cov_type='HAC', cov_kwds=dict(maxlags=12, use_correction=True)); r = newey(s.dk, X)[0]; near([q.params[1], q.bse[1]], [r.b['inf'], r.se['inf']]); print('with a curve in time ok')
k = u[Z + ['dk']].notna().all(axis=1) & (u.wt > 0); q = sm.WLS(u.dk[k].values, sm.add_constant(u.loc[k, Z].values), weights=u.wt[k].values).fit(cov_type='nw-groupsum', cov_kwds=dict(time=pd.factorize(u.m[k], sort=True)[0], maxlags=11, use_correction=False)); r = dkraay(u.dk, u[Z], u.m, 12, u.wt)[0]; near([q.params[1], q.bse[1]], [r.b['inf'], r.se['inf']], 1e-4); print('Driscoll-Kraay ok')
# 3. theory test: all month dummies written out, two-way clusters from statsmodels
r1, x1 = T.run(T.u); W = pd.concat([x1[['lived', 'age1', 'age2', 'inc', 'female', 'college']], pd.get_dummies(x1.m.astype(str)).astype(float)], axis=1)
q = sm.WLS(x1.dk.values, W.values, weights=x1.wt.values).fit(); near(q.params[0], r1.b['lived'])
V = sm.stats.sandwich_covariance.cov_cluster_2groups(q, pd.factorize(x1.m)[0], pd.factorize(x1.birth)[0], use_correction=True)[0]; print('theory: standard error', V[0, 0] ** .5, r1.se['lived']); near(V[0, 0] ** .5, r1.se['lived'], .02)
# 4. inflation lived through, by a plain loop, 200 people
z = x1.sample(200, random_state=3)
for m, a, l in z[['m', 'age', 'lived']].itertuples(index=False):
    num = den = 0.0
    for j in range(int(a)):
        i = T.I.get(m - 12 * j, np.nan)
        if i == i: w = ((a - j) / a) ** 2; num += w * i; den += w
    near(num / den, l)
print('inflation lived through ok'); print('all passed')
