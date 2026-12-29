"""The locked theory test (07_theory_plan.md): is the effect larger where more accidents happened before? T8 is in 03_draws.py."""
import importlib
from data import *
from est import *
C = importlib.import_module('02_checks'); s = C.s; L = C.L; L.clear(); log = C.log; D = C.D
st = s.groupby('ps').past.first(); z = np.log(st); z = (z - z.mean()) / z.std(); s['Z'] = s.ps.map(z); s['all_on'] = s.fixed_on + s.rot_on
for k in ('fixed_on', 'rot_on', 'all_on'): s[k + '_Z'] = s[k] * s.Z
months = pd.get_dummies(s.month.astype(str)).astype(float); ZM = [months[c] * s.Z for c in months]
def one(i, what, r, keys): 
    for k in keys: log(i, f'{what}: {k}', r.b[k], r.se[k], r.p[k], r.attrs['n'])
X1 = D + ['fixed_on_Z', 'rot_on_Z']; t1 = reg(s, 'accidents_dark', X1, extra=ZM); one('T1', 'night accidents', t1, ['fixed_on', 'rot_on', 'fixed_on_Z', 'rot_on_Z']); log('T1', 'smallest change it could find', 2.8 * t1.se['rot_on_Z'])
one('T2', 'all checkpoints together', reg(s, 'accidents_dark', ['all_on', 'team_on', 'all_on_Z'], extra=ZM), ['all_on', 'all_on_Z'])
s['third'] = s.ps.map(pd.qcut(st, 3, labels=False)); X3 = ['team_on']; E3 = [months[c] * (s.third == t) for t in (1, 2) for c in months]
for t in range(3):
    for k in ('fixed', 'rot'): s[f'{k}_{t}'] = s[k + '_on'] * (s.third == t); X3.append(f'{k}_{t}')
r = reg(s, 'accidents_dark', X3, extra=E3); one('T3', 'thirds by past accidents', r, X3[1:]); x, e, p = diff(r, 'rot_2', 'rot_0'); log('T3', 'rotating: top third minus bottom third', x, e, p)
for t in range(3): log('T3', f'mean night accidents without checkpoints, third {t}', s.loc[(s.third == t) & (s.treatment == 0), 'accidents_dark'].mean(), n=int((pd.qcut(st, 3, labels=False) == t).sum()), note=f'past accidents {st[pd.qcut(st, 3, labels=False) == t].min():.0f} to {st[pd.qcut(st, 3, labels=False) == t].max():.0f}')
one('T4', 'Poisson, log points', C.poisson(s, 'accidents_dark', X1, extra=ZM), X1[:2] + X1[3:])
s['H'] = s.highway; HM = [months[c] * s.H for c in months]
for k in ('fixed_on', 'rot_on'): s[k + '_H'] = s[k] * s.H
one('T5', 'highway in place of Z', reg(s, 'accidents_dark', D + ['fixed_on_H', 'rot_on_H'], extra=HM), ['fixed_on', 'rot_on', 'fixed_on_H', 'rot_on_H']); one('T5', 'both', reg(s, 'accidents_dark', X1 + ['fixed_on_H', 'rot_on_H'], extra=ZM + HM), ['fixed_on_Z', 'rot_on_Z', 'fixed_on_H', 'rot_on_H'])
for y in ('accidents_day', 'deaths_dark'): one('T6', y, reg(s, y, X1, extra=ZM), ['fixed_on_Z', 'rot_on_Z'])
J = {q: reg(s[s.ps != q], 'accidents_dark', X1, extra=[v[s.ps != q] for v in ZM]).loc['rot_on_Z'] for q in s.ps.unique()}
for nm, f in (('strongest', min), ('weakest', max)): v = f(J.values(), key=lambda v: v.b); log('T7', f'without one station, {nm}: rot_on_Z', v.b, v.se, v.p)
log('T7', 'without one station, p from and to', min(v.p for v in J.values()), p=max(v.p for v in J.values()), n=len(J))
L = pd.DataFrame(L); L.to_csv(os.path.join(OUT, 'theory.csv'), index=False); pd.set_option('display.width', 220, 'display.max_colwidth', 110); print(L.round(4).to_string())
