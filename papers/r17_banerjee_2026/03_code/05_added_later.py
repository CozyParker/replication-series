"""Looks added after the planned checks and the theory test were seen."""
import importlib
from data import *
from est import *
C = importlib.import_module('02_checks'); s = C.s; m = C.m; D = C.D; L = []
def log(i, what, b=np.nan, se=np.nan, p=np.nan, n=np.nan, note=''): L.append(dict(id=i, what=what, b=b, se=se, p=p, n=n, note=note))
def one(i, what, r, keys): 
    for k in keys: log(i, f'{what}: {k}', r.b[k], r.se[k], r.p[k], r.attrs['n'])
g = m[m.month == '2011-10'].groupby('ps').tc_strategy.first(); s['grp'] = s.ps.map(g); st = s.groupby('ps').past.first(); z = np.log(st); z = (z - z.mean()) / z.std(); s['Z'] = s.ps.map(z)
months = pd.get_dummies(s.month.astype(str)).astype(float); ZM = [months[c] * s.Z for c in months]
# A1 the two groups against the group without checkpoints, period by period (assignment of the main round; base April to August 2011)
P = [('2010-08', '2010-08'), ('2010-09', '2010-10'), ('2010-11', '2011-01'), ('2011-02', '2011-03'), ('2011-09', '2011-11'), ('2011-12', '2011-12'), ('2012-03', '2012-05'), ('2012-06', '2012-10')]; X = []
for i, (a, b) in enumerate(P):
    for k, nm in ((1, 'fixed'), (2, 'rot')): c = f'{nm} {a} to {b}'; s[c] = ((s.grp == k) & (s.month >= a) & (s.month <= b)) * 1.; X.append(c)
for y in ('accidents_dark', 'deaths_dark'): one('A1', f'{y}, against April to August 2011', reg(s, y, X), X)
# A2 one side only as the comparison
for nm, q in (('main round, only earlier months to compare with', s[(s.month >= '2011-02') & (s.month <= '2011-12')]), ('main round, only later months to compare with', s[s.month >= '2011-09'])): one('A2', nm, reg(q, 'accidents_dark', D), ['fixed_on', 'rot_on'])
# A3 one number for each station: September to December 2011 on the group, the level before, district and highway
w = lambda q: q.groupby('ps').apply(lambda x: np.average(x.accidents_dark, weights=x.days)); t = pd.DataFrame({'y': w(s[(s.month >= '2011-09') & (s.month <= '2011-12')]), 'pre': w(s[s.month <= '2011-08'])}); t['fixed'] = (g == 1) * 1.; t['rot'] = (g == 2) * 1.; f = s.groupby('ps')[['distcode', 'highway', 'lines']].first(); t['team'] = (s[s.month == '2011-10'].groupby('ps').lines.first() == 1) * 1.; t['blk'] = f.distcode.astype(int).astype(str) + '_' + f.highway.astype(str); t['ps'] = t.index; t['days'] = 1.; t['treatment'] = t.fixed + t.rot
one('A3', 'September to December 2011, with the level before', reg(t, 'y', ['fixed', 'rot', 'team', 'pre'], fe=('blk',)), ['fixed', 'rot', 'pre'])
# A4 the station without accident files in 2010 and 2011 (counted as zero in the authors' data)
q = s[s.thanacode != 63]; one('A4', 'without the station with missing files', reg(q, 'accidents_dark', D), ['fixed_on', 'rot_on'])
# A5 neighbours: Table A5, second part, leaves out the rotating group's own effect
for y in ('accidents_dark', 'deaths_dark', 'accidents_day'): r = reg(s, y, D + SPILL[3:]); one('A5', f'neighbours, with both own effects, {y}', r, ['fixed_on', 'rot_on'] + SPILL[3:])
# A6 false treatment for the theory test
q = s[s.month <= '2011-08'].copy()
for nm, k in (('fixed_false', 1), ('rot_false', 2)): q[nm] = ((q.grp == k) & (q.month >= '2011-04')) * 1.; q[nm + '_Z'] = q[nm] * q.Z
one('A6', 'theory, false treatment April to August 2011', reg(q, 'accidents_dark', D + ['fixed_false', 'rot_false', 'fixed_false_Z', 'rot_false_Z'], extra=[v.loc[q.index] for v in ZM]), ['fixed_false_Z', 'rot_false_Z'])
# A7 theory: percent change by third, Poisson; and past accidents replaced by night accidents before the main round (which also hold chance)
s['third'] = s.ps.map(pd.qcut(st, 3, labels=False)); X3 = ['team_on']
for k in range(3):
    for h in ('fixed', 'rot'): s[f'{h}_{k}'] = s[h + '_on'] * (s.third == k); X3.append(f'{h}_{k}')
r = C.poisson(s, 'accidents_dark', X3, extra=[months[c] * (s.third == k) for k in (1, 2) for c in months]); one('A7', 'Poisson, log points, thirds', r, X3[1:])
s['all_on'] = s.fixed_on + s.rot_on; s['all_on_Z'] = s.all_on * s.Z; one('A7', 'Poisson, log points, all checkpoints together', C.poisson(s, 'accidents_dark', ['all_on', 'team_on', 'all_on_Z'], extra=ZM), ['all_on', 'all_on_Z'])
# A8 share of the fall: what part of the accidents avoided falls in each third
for k in range(3): log('A8', f'rotating, third {k}: accidents avoided for each station and 30 days', -30 * reg(s, 'accidents_dark', X3, extra=[months[c] * (s.third == j) for j in (1, 2) for c in months]).b[f'rot_{k}'])
# A9 the 90 days after, each round apart
for nm, k in (('pilot', s.month <= '2011-01'), ('main', s.month >= '2011-02')):
    for h in ('fixed', 'rot'): s[f'{h}_after_{nm}'] = s[h + '_after'] * k
for y in ('accidents_dark', 'deaths_dark'): one('A9', f'90 days after, rounds apart, {y}', reg(s, y, ['fixed_during', 'rot_during', 'team_on', 'fixed_after_pilot', 'rot_after_pilot', 'fixed_after_main', 'rot_after_main']), ['fixed_after_pilot', 'rot_after_pilot', 'fixed_after_main', 'rot_after_main'])
log('A9', 'station-days in the 90 days after the main round, rotating', (s.rot_after_main * s.days).sum()); log('A9', 'station-days in the 90 days after the pilot, rotating', (s.rot_after_pilot * s.days).sum())
# A10 night by the recorded hour, and not by the night mark (daily files, to December 2011)
h = C.monthly(extra=C.HOURS); h = h[h.month <= '2011-12'].copy()
for nm, z in (('7 in the evening to 5 in the morning', [19, 20, 21, 22, 23, *range(5)]), ('6 in the evening to 6 in the morning', [18, 19, 20, 21, 22, 23, *range(6)]), ('5 in the evening to midnight', range(17, 24))): h['z'] = h[[f'accidents{k}' for k in z]].sum(axis=1); one('A10', 'night by the hour, ' + nm, reg(h, 'z', D), ['fixed_on', 'rot_on']); log('A10', 'mean without checkpoints, ' + nm, h.loc[h.treatment == 0, 'z'].mean())
h['z'] = h.accidents_dark - h[[f'accidents{k}' for k in [19, 20, 21, 22, 23, *range(5)]]].sum(axis=1); one('A10', 'marked as night less night by the hour (7 to 5)', reg(h, 'z', D), ['fixed_on', 'rot_on'])
q = read('admindata/accidents_daily_anon.dta'); q = q[q.accidents == 1]
for k in (0, 1, 18, 19, 20, 12): log('A10', f'share marked as night, one accident that day, hour {k}', q.loc[q[f'accidents{k}'] == 1, 'accidents_dark'].mean(), n=(q[f'accidents{k}'] == 1).sum())
L = pd.DataFrame(L); L.to_csv(os.path.join(OUT, 'added_later.csv'), index=False); pd.set_option('display.width', 220, 'display.max_colwidth', 110); print(L.round(4).to_string())
