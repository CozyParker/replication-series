"""Looks added after the planned checks and the theory test were seen."""
from data import *
from est import *
from scipy import stats
d = build(); L = []; T = ['salience', 'information', 'both']
def log(i, what, b=np.nan, se=np.nan, p=np.nan, n=np.nan, note=''): L.append(dict(id=i, what=what, b=b, se=se, p=p, n=n, note=note))
def one(i, what, r, keys):
    for k in keys: log(i, f'{what}: {k}', r.b[k], r.se[k], r.p[k], r.attrs['n'])
S = {'all': d, 'girls': d[d.female == 1], 'boys': d[d.female == 0]}; I = [c + '_i' for c in CON]
# A1 all characteristics together, without the dummies for missing answers (some are true for one or two people, which breaks the robust test)
for s, q in S.items(): r = reg(q, 'treat', I); k = [x for x in I if x in r.index]; w = r.b[k].values @ np.linalg.solve(r.attrs['V'].loc[k, k].values, r.b[k].values); log('A1', f'{s}: all characteristics together', p=1 - stats.f.cdf(w / len(k), len(k), r.attrs['df']))
# A2 change between the survey and the follow-up, for those who came back
for s, q in S.items():
    k = q[q.back == 1].copy(); k['fall'] = k.own_later - k.own; log('A2', f'{s}: control group, change in own hours', k[k.treat == 0].fall.mean(), k[k.treat == 0].fall.std() / np.sqrt((k.treat == 0).sum()), n=(k.treat == 0).sum())
    one('A2', f'{s}: change in own hours', reg(k, 'fall', ['treat'] + CX), ['treat']); one('A2', f'{s}: change in own hours, by treatment', reg(k, 'fall', T + CX), T); one('A2', f'{s}: later hours, information (one or both) against salience and control, as the authors', reg(k, 'own_later', ['info'] + CX), ['info'])
    one('A2', f'{s}: later hours, information (one or both) against control only', reg(k[k.salience == 0], 'own_later', ['treat'] + CX), ['treat'])
# A3 recruited through parents or not
for s, q in S.items():
    q = q.copy(); q['tp'] = q.treat * q.parentrec; X = ['treat', 'tp', 'parentrec'] + CX
    if s == 'all': q['tf'] = q.treat * q.female; X = ['tf'] + X
    one('A3', f'{s}, own hours, treated x recruited through parents', reg(q, 'own', X), ['tp'])
# A4 theory test in the two kinds of recruitment, girls against boys, and with weights
g = S['girls'].copy(); g['tR'] = g.treat * g.R
for k, w in ((0, 'not through parents'), (1, 'through parents')): one('A4', f'girls, treated x risk, recruited {w}', reg(g[g.parentrec == k], 'own', ['treat', 'tR'] + CX), ['tR'])
one('A4', 'girls, treated x risk, with weights', reg(g, 'own', ['treat', 'tR'] + CX, w='weight'), ['tR'])
q = d.copy(); q['tR'] = q.treat * q.R; q['tRf'] = q.tR * q.female; q['tf'] = q.treat * q.female; q['Rf'] = q.R * q.female; one('A4', 'treated x risk, girls minus boys', reg(q, 'own', ['treat', 'tf', 'tR', 'tRf', 'Rf'] + CX), ['tRf', 'tR'])
# A5 other characteristics in place of risk, for girls: how special is it?
for c in CON[1:]:
    g['z'] = (g[c + '_i'] - g[c + '_i'].mean()) / g[c + '_i'].std(); g['tz'] = g.treat * g.z; r = reg(g, 'own', ['treat', 'tz'] + CX); log('A5', f'girls, treated x {c}', r.b.tz, r.se.tz, r.p.tz, r.attrs['n'])
L = pd.DataFrame(L); L.to_csv(os.path.join(OUT, 'added_later.csv'), index=False); pd.set_option('display.width', 200, 'display.max_colwidth', 110); print(L.round(4).to_string(index=False, na_rep=''))
