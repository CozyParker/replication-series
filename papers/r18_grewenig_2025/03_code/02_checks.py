"""P2, P4 to P13 of the locked plan."""
from data import *
from est import *
from scipy import stats, optimize
L = []
def log(i, what, b=np.nan, se=np.nan, p=np.nan, n=np.nan, note=''): L.append(dict(id=i, what=what, b=b, se=se, p=p, n=n, note=note))
def one(i, what, r, keys):
    for k in keys: log(i, f'{what}: {k}', r.b[k], r.se[k], r.p[k], r.attrs['n'])
def ologit(q, y, x):
    q = q[q[y].notna()]; X = q[x].values.astype(float); X = X[:, X.std(0) > 0]; s = X.std(0); X = (X - X.mean(0)) / s; c = (q[y] / 10).astype(int).values; J = 5; k = X.shape[1]
    def unpack(t): cut = np.concatenate([[t[k]], t[k] + np.cumsum(np.exp(t[k + 1:]))]); return t[:k], np.concatenate([[-np.inf], cut, [np.inf]])
    F = lambda z: 1 / (1 + np.exp(-z))
    def ll(t): b, cut = unpack(t); e = X @ b; return -np.log(np.clip(F(cut[c + 1] - e) - F(cut[c] - e), 1e-12, 1)).sum()
    t0 = np.zeros(k + J - 1); t0[k] = -3; o = optimize.minimize(ll, t0, method='BFGS', options=dict(gtol=1e-3, maxiter=500)); return o.x[0] / s[0], np.sqrt(o.hess_inv[0, 0]) / s[0]
if __name__ == '__main__':
    a = build(True); d = build(); T = ['salience', 'information', 'both']; S = {'girls': d[d.female == 1], 'boys': d[d.female == 0]}
    # P2
    out = a[a.weight.isna()]; log('P2', 'people in the raw file and not in the sample', len(out)); t = pd.crosstab(a.weight.isna(), a.group)
    for g in t: log('P2', f'left out, {g}', t.loc[True, g] / t[g].sum(), n=t[g].sum())
    log('P2', 'left out: same share in all groups?', p=stats.chi2_contingency(t)[1]); r = reg(a[a.female == 1], 'own', ['treat'] + CX); one('P2', 'everybody in the raw file, girls, own hours', r, ['treat']); r = reg(a[a.female == 0], 'own', ['treat'] + CX); one('P2', 'everybody in the raw file, boys, own hours', r, ['treat'])
    P = {}
    for s, q in S.items():
        for y in ('own', 'gap'):
            r = reg(q, y, ['treat'] + CX); P[f'{s} {y}'] = r.p.treat; one('P4', f'{s}, {y}, no controls', reg(q, y, ['treat']), ['treat']); one('P4', f'{s}, {y}, weights', reg(q, y, ['treat'] + CX, w='weight'), ['treat'])
            c = q[q.treat == 0][y]; n = r.attrs['n']; log('P13', f'{s}, {y}: control mean', c.mean(), c.std()); log('P13', f'{s}, {y}: percent of the control mean', 100 * r.b.treat / c.mean(), 100 * r.se.treat / c.mean()); log('P13', f'{s}, {y}: in standard deviations', r.b.treat / c.std(), r.se.treat / c.std()); log('P13', f'{s}, {y}: smallest change it could find', 2.8 * r.se.treat); log('P13', f'{s}, {y}: interval from', r.b.treat - 1.96 * r.se.treat, note=f'to {r.b.treat + 1.96 * r.se.treat:.3f}')
    for k, v in holm(P).items(): log('P6', f'Holm, four main results, {k}', p=v)
    P = {f'{s} {y} {t}': reg(q, y, T + CX).p[t] for s, q in S.items() for y in ('own', 'gap') for t in T}
    for k, v in holm(P).items(): log('P6', f'Holm, twelve results of Table 2, {k}', p=v)
    # P5
    for c in CON:
        for s, q in {'all': d, **S}.items():
            if s != 'all' and c == 'female': continue
            r = reg(q, c, ['treat']); log('P5', f'{s}, {c}: treated minus control', r.b.treat, r.se.treat, r.p.treat, note=f'control {q[q.treat == 0][c].mean():.3f}')
    for s, q in S.items(): r = reg(q, 'treat', CX); k = [x for x in CX if x in r.index]; V = r.attrs['V'].loc[k, k].values; w = r.b[k].values @ np.linalg.pinv(V) @ r.b[k].values; log('P5', f'{s}: all characteristics together', p=1 - stats.f.cdf(w / len(k), len(k), r.attrs['df']))
    for c in ('own', 'partner', 'risk', 'patience'): d['x'] = d[c].isna() * 1.; r = reg(d, 'x', ['treat']); log('P5', f'no answer, {c}', d.x.mean(), note=f'treated minus control {r.b.treat:.4f}, p {r.p.treat:.3f}')
    # P7
    d['le20'] = (d.own <= 20) * 100.; d['ge30'] = (d.own >= 30) * 100.
    for s, q in {'girls': d[d.female == 1], 'boys': d[d.female == 0]}.items():
        for y in ('le20', 'ge30'): one('P7', f'{s}, {y}, percent (control {q[q.treat == 0][y].mean():.1f})', reg(q, y, ['treat'] + CX), ['treat'])
        b, e = ologit(q, 'own', ['treat'] + CX); log('P7', f'{s}, ordered logit', b, e, 2 * stats.norm.sf(abs(b / e)), len(q))
        for h, z in (('0 or 10', [0, 10]), ('20', [20]), ('30', [30]), ('40', [40])): log('P7', f'{s}, share at {h} hours: control, treated', q[q.treat == 0].own.isin(z).mean() * 100, note=f'treated {q[q.treat == 1].own.isin(z).mean() * 100:.1f}')      # 0 and 10 joined: very few people
    # P8
    for s, q in {'all': d, **S}.items():
        for t in T + ['treat']: r = reg(q, 'back', ['treat'] if t == 'treat' else T); log('P8', f'{s}, came back: {t}', r.b[t], r.se[t], r.p[t], note=f'control {q[q.treat == 0].back.mean():.3f}')
        k = q[q.back == 1]
        for y in ('own', 'own_later'): r = reg(k, y, ['treat'] + CX); log('P8', f'{s} who came back, {y}: treated', r.b.treat, r.se.treat, r.p.treat, r.attrs['n']); r = reg(k, y, T + CX); [log('P8', f'{s} who came back, {y}: {t}', r.b[t], r.se[t], r.p[t], r.attrs['n']) for t in T]
    # P9
    d['treat_f'] = d.treat * d.female
    for c in CX:
        if c != 'female_i' and c != 'female_m': d[c + '_f'] = d[c] * d.female
    FX = [c + '_f' for c in CX if c not in ('female_i', 'female_m')]
    for y in ('own', 'gap'): one('P9', f'girls minus boys, {y}', reg(d, y, ['treat', 'treat_f'] + CX + FX), ['treat_f'])
    for s, q in S.items():
        for y in ('own', 'gap'):
            r = reg(q, y, T + CX)
            for u, v in (('both', 'salience'), ('both', 'information'), ('information', 'salience')): log('P9', f'{s}, {y}: {u} minus {v}', *combo(r, {u: 1, v: -1}))
    # P10 to P12
    for s, q in S.items():
        for y in ('own_nochild', 'gap_nochild'): one('P10', f'{s}, {y} (control {q[q.treat == 0][y].mean():.1f})', reg(q, y, ['treat'] + CX), ['treat'])
        cut = d.seconds.quantile(.1); one('P11', f'{s}, own hours, without the fastest tenth', reg(q[q.seconds > cut], 'own', ['treat'] + CX), ['treat'])
        for k, w in ((0, 'not through parents'), (1, 'through parents')): one('P11', f'{s}, own hours, recruited {w}', reg(q[q.parentrec == k], 'own', ['treat'] + CX), ['treat'])
        one('P12', f"{s}, partner's hours (control {q[q.treat == 0].partner.mean():.1f})", reg(q, 'partner', ['treat'] + CX), ['treat'])
    L = pd.DataFrame(L); L.to_csv(os.path.join(OUT, 'checks.csv'), index=False); pd.set_option('display.width', 200, 'display.max_colwidth', 90); print(L[~((L.id == 'P5') & (L.p > .1))].round(4).to_string(index=False, na_rep=''))
