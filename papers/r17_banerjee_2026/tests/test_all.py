"""Second software (statsmodels), the authors' own data build, and a slow version of one step. python tests/test_all.py, with R17_SOURCE set."""
import sys, pathlib, warnings; warnings.filterwarnings('ignore'); sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / '03_code'))
import statsmodels.api as sm, statsmodels.formula.api as smf
from perm import *
from est import *
near = lambda a, b, t=1e-6: np.testing.assert_allclose(a, b, rtol=t)
m = monthly(); s = m[m.deaths_dark.notna()].copy()
# 1. our station-months against the authors' file
a = read('MonthlyDataset_pilot_anon.dta'); a['month'] = a.month.dt.to_period('M'); a['during'] = a.treatXintervention; j = m.merge(a, on=K + ['month', 'during'], how='outer', indicator=True, suffixes=('', '_a')); assert (j._merge == 'both').all() and len(j) == 5090
for x, y in dict(accidents='accidents_a', accidents_dark='accidents_dark_a', deaths_dark='deaths_dark_a', accidents_day='accidents_day_a', deaths_day='deaths_day_a', days='mweight', fixed_on='fixedXpooled', rot_on='surpriseXpooled', team_on='linesXpooled').items(): assert np.nanmax(abs(j[x] - j[y])) < 1e-6 and (j[x].isna() == j[y].isna()).all(), x
print('station-months equal to the authors\' file: 5090')
# 2. all dummies written out, clustered errors from statsmodels
s['mo'] = s.month.astype(str); D = ['fixed_on', 'rot_on', 'team_on']
for y in ('accidents_dark', 'deaths_dark'):
    q = smf.wls(f'{y} ~ fixed_on + rot_on + team_on + C(ps) + C(mo)', s, weights=s.days).fit(cov_type='cluster', cov_kwds=dict(groups=s.ps)); r = reg(s, y, D); near(q.params[D], r.b); near(q.bse[D], r.se, 1e-4)
print('Table 4, columns 3 and 4: ok')
# 3. theory test
st = s.groupby('ps').past.first(); z = np.log(st); z = (z - z.mean()) / z.std(); s['Z'] = s.ps.map(z); s['fz'] = s.fixed_on * s.Z; s['rz'] = s.rot_on * s.Z
q = smf.wls('accidents_dark ~ rz + fz + fixed_on + rot_on + team_on + C(ps) + C(mo) + C(mo):Z', s, weights=s.days).fit(cov_type='cluster', cov_kwds=dict(groups=s.ps)); t = pd.read_csv(os.path.join(OUT, 'theory.csv')).set_index('what'); near(q.params['rz'], t.b['night accidents: rot_on_Z'], 1e-5); near(q.bse['rz'], t.se['night accidents: rot_on_Z'], 1e-2)
print('theory test:', q.params['rz'], q.bse['rz'])
# 4. Poisson
c = pd.read_csv(os.path.join(OUT, 'checks.csv')).set_index('what'); k = s[s.groupby('ps').accidents_dark.transform('sum') > 0]; q = smf.glm('accidents_dark ~ fixed_on + rot_on + team_on + C(ps) + C(mo)', k, family=sm.families.Poisson(), freq_weights=k.days).fit(); near(q.params['rot_on'], c.b['Poisson, log points, accidents_dark: rot_on'], 1e-4); print('Poisson: ok')
# 5. the fast rows used for new draws, against the slow ones
L = Lot(); b, _ = L.fit(np.arange(L.n)); near(b, reg(s, 'accidents_dark', D).b.values); print('draws, real assignment: ok')
# 6. the treatment period of ten stations, by a plain loop over the schedule
d = daily(); rng = np.random.default_rng(2)
for k, x in list(d.groupby(K))[::19]:
    x = x[x.date > '2011-01-31']; on = [t for t, v, e in zip(x.date, x.roadblock, x.extra_staff) if v == 1 and e != e]
    for t, u, v in zip(x.date, x.during, x.after): assert u == (len(on) > 0 and min(on) <= t <= max(on)) and v == (len(on) > 0 and 0 < (t - max(on)).days <= 90)
print('periods: ok'); print('all passed')
