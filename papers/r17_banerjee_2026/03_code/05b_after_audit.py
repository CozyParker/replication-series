"""Looks added after the first audit (its ids A3 to A9)."""
import importlib
import data
from data import *
from est import *
C = importlib.import_module('02_checks'); s = C.s; D = C.D; L = []
def log(i, what, b=np.nan, se=np.nan, p=np.nan, n=np.nan, note=''): L.append(dict(id=i, what=what, b=b, se=se, p=p, n=n, note=note))
def one(i, what, r, keys):
    for k in keys: log(i, f'{what}: {k}', r.b[k], r.se[k], r.p[k], r.attrs['n'])
def line(i, what, r, c):      # a sum of coefficients with weights c
    v = np.array([c.get(k, 0) for k in r.index]); b = v @ r.b.values; e = (v @ r.attrs['V'] @ v) ** .5; log(i, what, b, e, 2 * stats.t.sf(abs(b / e), r.attrs['df']), r.attrs['n']); return b, e
g = s[s.month == '2011-10'].groupby('ps').tc_strategy.first(); log('B1', 'stations in the main round: none, fixed, rotating', note=str(g.value_counts().sort_index().to_dict()))
v = read('rawdata/survey_schedule_daywise_anon.dta')
# B4 past accidents of 2008 and 2009 only
d0 = daily()[K + ['accidents2008', 'accidents2009', 'accidents2010']].drop_duplicates(K); q = v[v.accidents2008.notna()].drop_duplicates(K).set_index(K); log('B4', 'accidents in all stations 2008, 2009, 2010', note=str([float(q[f'accidents{y}'].sum()) for y in (2008, 2009, 2010)]))
z = np.log(q.accidents2008 + q.accidents2009); idx = s.drop_duplicates('ps').set_index(K).ps; z.index = [idx.get(i, np.nan) for i in z.index]; z = z[z.index.notna()]; z = (z - z.mean()) / z.std(); s['Z'] = s.ps.map(z); months = pd.get_dummies(s.month.astype(str)).astype(float); ZM = [months[c] * s.Z for c in months]
for k in ('fixed', 'rot'): s[k + '_Z'] = s[k + '_on'] * s.Z
s['all_on'] = s.fixed_on + s.rot_on; s['all_Z'] = s.all_on * s.Z
one('B4', 'theory, 2008 and 2009 only', reg(s, 'accidents_dark', D + ['fixed_Z', 'rot_Z'], extra=ZM), ['fixed_Z', 'rot_Z']); one('B4', 'theory, 2008 and 2009 only, all checkpoints', reg(s, 'accidents_dark', ['all_on', 'team_on', 'all_Z'], extra=ZM), ['all_Z']); one('B4', 'theory, 2008 and 2009 only, Poisson log points', C.poisson(s, 'accidents_dark', D + ['fixed_Z', 'rot_Z'], extra=ZM), ['fixed_Z', 'rot_Z'])
# B5 the two kinds of teams
for y in ('accidents_dark', 'deaths_dark'):
    r = reg(s, y, D); mu = np.average(s.loc[s.treatment == 0, y], weights=s.loc[s.treatment == 0, 'days']); log('B5', f'{y}, mean without checkpoints', mu)
    for h in ('rot', 'fixed'):
        w = s[h + '_on'] * s.days; f = (w * s.team).sum() / w.sum(); log('B5', f'{h}, share of days with the other team', f); line('B5', f'{y}, {h}, own staff', r, {h + '_on': 1}); line('B5', f'{y}, {h}, team from the police lines', r, {h + '_on': 1, 'team_on': 1}); b, e = line('B5', f'{y}, {h}, average over both teams', r, {h + '_on': 1, 'team_on': f}); nn = {'rot': 1505, 'fixed': 1475}[h]; sd = w.sum(); log('B5', f'{y}, {h}, average over both teams, for each 100 assigned', b * sd / nn * 100, e * sd / nn * 100); log('B5', f'{y}, {h}, average over both teams, percent', b / mu * 100, e / mu * 100)
    one('B5', f'{y}, difference between teams', r, ['team_on'])
# B8 night by the hour and by sunset, same months as the mark
def sun(t):                    # Rajasthan: 26.5 north, 74.5 east; hours of Indian time
    n = t.dayofyear; B = 2 * np.pi * (n - 81) / 364; eq = 9.87 * np.sin(2 * B) - 7.53 * np.cos(B) - 1.5 * np.sin(B); dec = np.radians(23.45 * np.sin(2 * np.pi * (284 + n) / 365)); la = np.radians(26.5); ha = np.degrees(np.arccos((np.sin(np.radians(-.83)) - np.sin(la) * np.sin(dec)) / (np.cos(la) * np.cos(dec)))) / 15; noon = 12 - eq / 60 + (82.5 - 74.5) / 15; return noon - ha, noon + ha
x = daily(); day = pd.Series({t: sun(t) for t in x.date.unique()}); lo, hi = x.date.map(lambda t: day[t][0]), x.date.map(lambda t: day[t][1]); x['sunset'] = sum(x[f'accidents{h}'].fillna(0) * ((h + .5 > hi) | (h + .5 < lo)) for h in range(24)); data.daily = lambda after=AFTER: x
h = C.monthly(extra=C.HOURS + ['sunset']); h = h[h.month <= '2011-12'].copy()
N = {'mark': 'accidents_dark', '7 to 5': [19, 20, 21, 22, 23, *range(5)], '6 to 6': [18, 19, 20, 21, 22, 23, *range(6)], 'sunset': 'sunset', '5 to midnight': range(17, 24)}
for nm, z in N.items():
    h['z'] = h[z] if isinstance(z, str) else h[[f'accidents{k}' for k in z]].sum(axis=1); r = reg(h, 'z', D); k0 = h.treatment == 0; mu = np.average(h.z[k0], weights=h.days[k0]); one('B8', f'2010 and 2011, night by {nm}', r, ['fixed_on', 'rot_on']); log('B8', f'{nm}: mean without', mu, note=f"simple mean {h.z[k0].mean():.5f}"); log('B8', f'{nm}: percent, rotating', r.b.rot_on / mu * 100, r.se.rot_on / mu * 100)
    h['gap'] = h.accidents_dark - h.z
    if nm != 'mark': one('B8', f'mark less {nm}', reg(h, 'gap', D), ['fixed_on', 'rot_on'])
o = read('admindata/accidents_daily_anon.dta'); o = o[(o.accidents == 1) & (o.accidents18 == 1)]
for i, q in o.groupby(o.date.dt.month): log('B8', f'hour 18 marked as night, month {i}', q.accidents_dark.mean(), n=len(q))
# B9 by day, in the same months and with 2012
one('B9', 'by day (mark), 2010 and 2011', reg(h, 'accidents_day', D), ['fixed_on', 'rot_on']); one('B9', 'by day (mark), all months', reg(s, 'accidents_day', D), ['fixed_on', 'rot_on'])
h['z'] = h[[f'accidents{k}' for k in range(5, 17)]].sum(axis=1); one('B9', '5 in the morning to 5 in the evening', reg(h, 'z', D), ['fixed_on', 'rot_on'])
L = pd.DataFrame(L); L.to_csv(os.path.join(OUT, 'after_audit.csv'), index=False); pd.set_option('display.width', 200, 'display.max_colwidth', 90); print(L.round(4).to_string(na_rep=''))
