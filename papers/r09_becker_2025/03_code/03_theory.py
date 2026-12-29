"""T1 to T4 of 07_theory_plan.md."""
import numpy as np, pandas as pd
from data import wvs, OUT
from ols import fit
w = wvs(); y, h, L = 'std_abortion_disapproval', 'std_herding', 'ethnologue_name'
a = w.dropna(subset=[y, 'age', 'female']); u = a.dropna(subset=['urban']); rows = []
def add(t, term, r, i): rows.append(dict(test=t, term=term, coef=r['b'][i], se=r['se'][i], p=r['p'][i], lo=r['lo'][i], hi=r['hi'][i], n=r['n'], clusters=r['clusters'], smallest_detectable=2.8 * r['se'][i]))
X = lambda d: np.column_stack([d[h] * d.urban, d[h], d.urban])
r = fit(u[y], X(u), u.country, u[L])
for i, t in enumerate(('herding x city', 'herding, outside cities', 'city')): add('T1', t, r, i)
r = fit(u[y], np.column_stack([u[h] * u.urban, u[h]]), u.country + u.urban.astype(str), u[L]); add('T2', 'herding x city', r, 0)
g = (a.age - a.age.mean()) / 10
r = fit(a[y], np.column_stack([a[h] * g, a[h], g, pd.get_dummies(a.year, drop_first=True).to_numpy(float)]), a.country, a[L]); add('T3', 'herding x age (per 10 years)', r, 0)
o = []
for c in sorted(u.country.unique()):
    d = u[u.country != c]; r = fit(d[y], X(d), d.country, d[L]); o.append((c, r['b'][0], r['se'][0], r['p'][0]))
o = pd.DataFrame(o, columns=['left_out', 'coef', 'se', 'p']); o.to_csv(OUT / 'theory_leave_one_country_out.csv', index=False, float_format='%.6g')
t = pd.DataFrame(rows); t.to_csv(OUT / 'theory.csv', index=False, float_format='%.6g'); print(t.to_string()); print('T4', o.coef.min(), o.coef.max(), (o.p < .05).sum(), 'of', len(o))
