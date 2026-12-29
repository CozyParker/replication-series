"""T1 to T7, T9, T10 of the locked theory plan. T8 is in 03_draws.py."""
from data import *
from est import *
d = build(); L = []; T = ['salience', 'information', 'both']
def log(i, what, b=np.nan, se=np.nan, p=np.nan, n=np.nan, note=''): L.append(dict(id=i, what=what, b=b, se=se, p=p, n=n, note=note))
def one(i, what, r, keys):
    for k in keys: log(i, f'{what}: {k}', r.b[k], r.se[k], r.p[k], r.attrs['n'])
for a, z in (('R', 'R'), ('T', 'T'), ('N', 'N')): d['treat_' + a] = d.treat * d[z]
d['treat_f'] = d.treat * d.female
for t in T: d[t + '_R'] = d[t] * d.R
g, b = d[d.female == 1], d[d.female == 0]
r = reg(g, 'own', ['treat', 'treat_R', 'R'] + CX); one('T1', 'girls, own hours', r, ['treat', 'treat_R']); log('T1', 'smallest coefficient it could find', 2.8 * r.se.treat_R); one('T1', 'girls, own hours: risk among controls', r, ['R'])
r = reg(d, 'own', ['treat', 'treat_f', 'treat_R', 'R'] + CX); one('T2', 'all, own hours', r, ['treat_R']); one('T2', 'boys only, own hours', reg(b, 'own', ['treat', 'treat_R', 'R'] + CX), ['treat_R'])
m = d.risk.median(); log('T3', 'median of risk', m)
for w, q in (('below the median', g[g.risk < m]), ('median or above', g[g.risk >= m])): one('T3', f'girls, risk {w} (control {q[q.treat == 0].own.mean():.1f})', reg(q, 'own', ['treat'] + CX), ['treat'])
one('T4', 'girls, gap', reg(g, 'gap', ['treat', 'treat_R', 'R'] + CX), ['treat_R'])
one('T5', 'girls, patience', reg(g, 'own', ['treat', 'treat_T', 'T'] + CX), ['treat_T']); one('T5', 'girls, both', reg(g, 'own', ['treat', 'treat_R', 'R', 'treat_T', 'T'] + CX), ['treat_R', 'treat_T'])
one('T6', 'girls, own hours without a child', reg(g, 'own_nochild', ['treat', 'treat_R', 'R'] + CX), ['treat_R'])
for w, q in (('girls', g), ('all', d)): one('T7', f'{w}, risk (0 to 10) as the outcome (control {q[q.treat == 0].risk.mean():.2f})', reg(q, 'risk', ['treat'] + [c for c in CX if 'risk' not in c]), ['treat'])
one('T9', 'girls, own hours', reg(g, 'own', T + [t + '_R' for t in T] + ['R'] + CX), [t + '_R' for t in T])
one('T10', 'girls, own hours, with the wish to meet expectations', reg(g, 'own', ['treat', 'treat_R', 'R', 'treat_N', 'N'] + CX), ['treat_R', 'treat_N']); log('T10', 'correlation of risk and the wish to meet expectations, girls', g[['risk', 'conform']].corr().iloc[0, 1])
L = pd.DataFrame(L); L.to_csv(os.path.join(OUT, 'theory.csv'), index=False); pd.set_option('display.width', 200, 'display.max_colwidth', 90); print(L.round(4).to_string(index=False, na_rep=''))
