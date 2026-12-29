"""The checks planned before any estimate (01_identification.md, P2 to P15; P1 is 01_match.py). P3 is in 03_draws.py."""
from data import *
from est import *
L = []
def log(i, what, b=np.nan, se=np.nan, p=np.nan, n=np.nan, note=''): L.append(dict(id=i, what=what, b=b, se=se, p=p, n=n, note=note))
def one(i, what, r, keys=('fixed_on', 'rot_on')):
    for k in keys: log(i, f'{what}: {k}', r.b[k], r.se[k], r.p[k], r.attrs['n'])
m = monthly(); s = m[m.deaths_dark.notna()].copy(); D = ['fixed_on', 'rot_on', 'team_on']; O = ['accidents_day', 'deaths_day', 'accidents_dark', 'deaths_dark']
base = {y: reg(s, y, D) for y in O}; H = base['accidents_dark']
for y in O: one('P1', y, base[y])
# P2
a = read('MonthlyDataset_pilot_anon.dta'); a['month'] = a.month.dt.to_period('M'); a['during'] = a.treatXintervention; j = m.merge(a[K + ['month', 'during', 'accidents_dark', 'deaths_dark', 'surpriseXpooled']], on=K + ['month', 'during'], suffixes=('', '_a'))
log('P2', 'largest gap to the authors\' file, night accidents', (j.accidents_dark - j.accidents_dark_a).abs().max(), n=len(j)); log('P2', 'largest gap, rotating x period', (j.rot_on - j.surpriseXpooled).abs().max(), n=len(j))
# P4 wild cluster bootstrap, null imposed
def wild(X, k, y='accidents_dark', B=999, seed=1):
    w = s.days.values.astype(float); c = [pd.factorize(s.ps)[0], pd.factorize(s.month)[0]]; M = demean(np.column_stack([s[y]] + [s[x] for x in X]), w, c); Y, Z = M[:, 0], M[:, 1:]; g = c[0]; G = g.max() + 1; i = X.index(k)
    B0 = np.linalg.inv((Z * w[:, None]).T @ Z); R = np.delete(Z, i, 1); b0 = np.linalg.solve((R * w[:, None]).T @ R, (R * w[:, None]).T @ Y); f = R @ b0; e = Y - f
    def t(v): b = B0 @ (Z * w[:, None]).T @ v; S = np.column_stack([np.bincount(g, q, G) for q in (Z * (w * (v - Z @ b))[:, None] @ B0).T]); return b[i] / np.sqrt((S[:, i] ** 2).sum())
    rng = np.random.default_rng(seed); t0 = t(Y); return np.mean([abs(t(demean((f + e * rng.choice([-1, 1], G)[g])[:, None], w, c)[:, 0])) >= abs(t0) for _ in range(B)])
log('P4', 'wild cluster bootstrap, rotating', H.b['rot_on'], p=wild(D, 'rot_on', B=9999), n=9999)
# P5
J = {q: reg(s[s.ps != q], 'accidents_dark', D).loc['rot_on'] for q in s.ps.unique()}; lo, hi = min(J, key=lambda q: J[q].b), max(J, key=lambda q: J[q].b)
for nm, q in (('strongest', lo), ('weakest', hi)): log('P5', f'without one station, {nm}', J[q].b, J[q].se, J[q].p)
log('P5', 'without one station, highest p', p=max(v.p for v in J.values()), n=len(J))
for q in sorted(s.distcode.unique()): r = reg(s[s.distcode != q], 'accidents_dark', D); log('P5', f'without district {q}: rot_on', r.b['rot_on'], r.se['rot_on'], r.p['rot_on'], r.attrs['n'])
# P6
d = daily(); st = d.groupby(K).agg(g=('main_strategy', 'first'), past=('past', 'first'), highway=('highway', 'first'), urban=('urban', 'first')); pre = d[d.date < '2011-09-01'].groupby(K)[['accidents_dark', 'deaths_dark', 'accidents_day']].mean(); st = st.join(pre); st['pre_aug10'] = d[d.date < '2010-09-01'].groupby(K).accidents_dark.mean()
import warnings; warnings.filterwarnings('ignore')
from scipy import stats as S
for c in ('past', 'highway', 'urban', 'accidents_dark', 'deaths_dark', 'accidents_day', 'pre_aug10'):
    v = [st.loc[st.g == k, c].dropna() for k in (0, 1, 2)]; log('P6', f'before the main round, {c}: none {v[0].mean():.4f}, fixed {v[1].mean():.4f}, rotating {v[2].mean():.4f}; rotating minus none', v[2].mean() - v[0].mean(), p=S.ttest_ind(v[2], v[0], equal_var=False).pvalue, n=sum(map(len, v)))
q = s[s.month <= '2011-08'].copy(); g = st.g.reindex(pd.MultiIndex.from_frame(q[K])).values
for nm, k in (('fixed_false', 1), ('rot_false', 2)): q[nm] = ((g == k) & (q.month >= '2011-04')) * 1.
for y in ('accidents_dark', 'deaths_dark'): one('P6', f'false treatment April to August 2011, {y}', reg(q, y, D + ['fixed_false', 'rot_false']), ('fixed_false', 'rot_false'))
q2 = q[q.month >= '2011-02']; 
# P7
for nm, q in (('pilot', s[s.month <= '2011-01']), ('main round', s[s.month >= '2011-02']), ('main round, without stations treated in the pilot', s[(s.month >= '2011-02') & ~s.ps.isin(s.ps[s.pilot_treated == 1])])):
    for y in ('accidents_dark', 'deaths_dark'): one('P7', f'{nm}, {y}', reg(q, y, D))
# P8
for y in ('accidents_dark', 'deaths_dark'): r = reg(s, y, ['fixed_during', 'fixed_after', 'rot_during', 'rot_after', 'team_on']); one('P8', f'during and after apart, {y}', r, ('fixed_during', 'fixed_after', 'rot_during', 'rot_after'))
for n in (60, 120): q = monthly(n); one('P8', f'{n} days after, accidents_dark', reg(q[q.deaths_dark.notna()], 'accidents_dark', D))
# P9 Poisson
def poisson(d, y, X, extra=None):
    d = d[d.groupby('ps')[y].transform('sum') > 0]; w = d.days.values.astype(float); Y = d[y].values; A = [d[X].values.astype(float), pd.get_dummies(d.ps).values.astype(float), pd.get_dummies(d.month.astype(str)).values[:, 1:].astype(float)]
    if extra is not None: A.append(np.column_stack([e.loc[d.index].values for e in extra])[:, 1:])
    A = np.column_stack(A); mu = (Y + Y.mean()) / 2; eta = np.log(mu)
    for _ in range(100):
        z = eta + (Y - mu) / mu; W = w * mu; B = np.linalg.pinv((A * W[:, None]).T @ A, hermitian=True); b = B @ (A * W[:, None]).T @ z; new = A @ b; done = abs(new - eta).max() < 1e-9; eta = np.clip(new, -30, 10); mu = np.exp(eta)
        if done: break
    c = pd.factorize(d.ps)[0]; h = A * (w * (Y - mu))[:, None] @ B[:, :len(X)]; q = np.column_stack([np.bincount(c, h[:, i]) for i in range(len(X))]); g = c.max() + 1; se = np.sqrt((q ** 2).sum(0) * g / (g - 1)); r = pd.DataFrame({'b': b[:len(X)], 'se': se, 'p': 2 * S.norm.sf(abs(b[:len(X)] / se))}, X); r.attrs['n'] = len(d); return r
if __name__ == '__main__':
    for y in ('accidents_dark', 'deaths_dark'): one('P9', f'Poisson, log points, {y}', poisson(s, y, D))
    # P10
    s['one'] = 1.; s['dm'] = s.distcode.astype(str) + s.month.astype(str)
    for y in ('accidents_dark', 'deaths_dark'): one('P10', f'no weights, {y}', reg(s, y, D, w=None)); one('P10', f'month effects for each district, {y}', reg(s, y, D, fe=('ps', 'dm')))
    one('P10', 'day and night, with January and February 2012, accidents', reg(m, 'accidents', D)); one('P10', 'day and night, with January and February 2012, deaths', reg(m, 'deaths', D))
    # P11
    h = monthly(extra=HOURS); h = h[h.month <= '2011-12'].copy(); one('P11', 'night accidents, daily files only (to December 2011)', reg(h, 'accidents_dark', D))
    for nm, z in (('17 to 19', (17, 18)), ('19 to 22, when checkpoints ran', (19, 20, 21)), ('22 to 24', (22, 23)), ('0 to 5', range(5)), ('5 to 17', range(5, 17)), ('hour not known', (99,))):
        h['z'] = h[[f'accidents{k}' for k in z]].sum(axis=1); one('P11', f'accidents {nm}', reg(h, 'z', D)); log('P11', f'mean {nm}', h.loc[h.treatment == 0, 'z'].mean())
    # P12
    for y in ('accidents', 'deaths'): one('P12', f'day and night, {y}', reg(s, y, D))
    # P13
    for y in ('accidents_dark', 'deaths_dark'): x, e, p = diff(base[y], 'rot_on', 'fixed_on'); log('P13', f'rotating minus fixed, {y}', x, e, p)
    # P14 Holm
    def holm(p): p = np.array(p); o = np.argsort(p); q = np.empty(len(p)); q[o] = np.minimum(1, np.maximum.accumulate(p[o] * np.arange(len(p), 0, -1))); return q
    P = [(y, k) for y in ('accidents_dark', 'deaths_dark') for k in ('fixed_on', 'rot_on')]
    for (y, k), v in zip(P, holm([base[y].p[k] for y, k in P])): log('P14', f'Holm, four main results, {y} {k}', p=v)
    P = [(y, k) for y in O for k in ('fixed_on', 'rot_on')]
    for (y, k), v in zip(P, holm([base[y].p[k] for y, k in P])): log('P14', f'Holm, eight results of columns 1 to 4, {y} {k}', p=v)
    # P15
    for y in ('accidents_dark', 'deaths_dark'):
        r = base[y]; mean = r.attrs['mean']; log('P15', f'mean without checkpoints, a day, {y}', mean)
        for k, z in (('rot', 'rot_on'), ('fixed', 'fixed_on')):
            log('P15', f'{y}, {k}: percent of the mean', 100 * r.b[z] / mean, 100 * r.se[z] / mean); log('P15', f'{y}, {k}: for each station and 30 days', 30 * r.b[z], 30 * r.se[z]); log('P15', f'{y}, {k}: smallest change it could find', 2.8 * r.se[z])
            n = s.loc[(s[z] > 0) | ((s[k] == 1) & (s.assigned > 0)), 'assigned'].sum(); days = (s[z] * s.days).sum(); log('P15', f'{y}, {k}: for each 100 assigned checkpoints', 100 * r.b[z] * days / n, 100 * r.se[z] * days / n, note=f'{n:.0f} checkpoints, {days:.0f} station-days')
    L = pd.DataFrame(L); L.to_csv(os.path.join(OUT, 'checks.csv'), index=False); pd.set_option('display.width', 220, 'display.max_colwidth', 110); print(L.round(4).to_string())
