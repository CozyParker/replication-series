"""Headline and P1 to P4 of 01_identification.md."""
import numpy as np, pandas as pd
from data import wvs, atlas, OUT
from ols import fit
D = lambda *c: np.column_stack([pd.get_dummies(x, drop_first=True).to_numpy(float) for x in c])
rows = []
def add(check, spec, paper, r, i=0, term='herding'):
    rows.append(dict(check=check, spec=spec, term=term, paper_coef=paper[0], paper_se=paper[1], paper_n=paper[2],
                     coef=r['b'][i], se=r['se'][i], p=r['p'][i], lo=r['lo'][i], hi=r['hi'][i], n=r['n'],
                     clusters=r['clusters'], first_stage_F=r.get('F')))
w = wvs(); y, h, L = 'std_abortion_disapproval', 'std_herding', 'ethnologue_name'
a = w.dropna(subset=[y, 'age', 'female'])
add('Headline', 'Table A2 col 1', (.049, .011, 205201), fit(a[y], a[h], a.country, a[L]))
X2 = np.column_stack([a[[h, 'age', 'female']], D(a.year)])
add('P1', 'Table A2 col 2', (.046, .008, 205201), fit(a[y], X2, a.country, a[L]))
X3 = np.column_stack([a[[h, 'age', 'female', 'year_of_obs']], D(a.year)])
add('P1', 'Table A2 col 3', (.041, .008, 205201), fit(a[y], X3, a.country, a[L]))
k = a.dropna(subset=['urban', 'hierabovelocal', 'polygyny', 'kinship_score', 'religion', 'edu', 'marital'])
X4 = np.column_stack([k[[h, 'age', 'female', 'year_of_obs', 'urban', 'hierabovelocal', 'polygyny', 'kinship_score']],
                      D(k.year, k.religion, k.edu, k.marital)])
add('P1', 'Table A2 col 4', (.036, .012, 158909), fit(k[y], X4, k.country, k[L]))
e = atlas()
for out, name, t in (('patrilocal', 'lives with husband\'s family', ((.21, .013, 1167), (.095, .014, 1167))),
                     ('insistence_on_virginity', 'insists on virginity', ((.061, .021, 592), (.052, .025, 592)))):
    q = e.dropna(subset=[out, h])
    for j, fe in enumerate((np.zeros(len(q)), q.continent)):
        add('P2', f'Table 1: {name}, ' + ('continent effects' if j else 'no continent effects'), t[j], fit(q[out], q[h], fe))
v = w.dropna(subset=[y, 'std_relsuit_25km'])
add('P3', 'Table 2 col 1, OLS', (.057, .010, 167073), fit(v[y], v[h], v.country, v[L]))
add('P3', 'Table 2 col 2, instrument', (.14, .115, 167073), fit(v[y], v[h], v.country, v[L], Z=v.std_relsuit_25km.to_numpy()))
q = w.dropna(subset=[y])
r = fit(q[y], q[[h, 'plow']], q.country, q[L])
add('P4', 'Table 3, plough added', (.048, .010, 205644), r); add('P4', 'Table 3, plough added', (.013, .033, 205644), r, 1, 'plough')
t = pd.DataFrame(rows); t.to_csv(OUT / 'match.csv', index=False, float_format='%.6g'); print(t.drop(columns=['lo', 'hi']).round(4).to_string())
