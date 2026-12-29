"""P5 to P13 of 01_identification.md."""
import numpy as np, pandas as pd
from data import wvs, atlas, OUT
from ols import fit, wild, demean, codes
w = wvs(); y, h, L = 'std_abortion_disapproval', 'std_herding', 'ethnologue_name'
a = w.dropna(subset=[y, 'age', 'female']).reset_index(drop=True); rows = []
def add(check, spec, r, note=''):
    rows.append(dict(check=check, spec=spec, coef=r['b'][0], se=r['se'][0], p=r['p'][0], lo=r['lo'][0], hi=r['hi'][0],
                     n=r['n'], clusters=r['clusters'], note=note))
def loo(d, col, name, f):
    o = []
    for v in sorted(d[col].unique()):
        r = f(d[d[col] != v]); o.append((v, r['b'][0], r['se'][0], r['p'][0], r['n']))
    o = pd.DataFrame(o, columns=['left_out', 'coef', 'se', 'p', 'n']); o.to_csv(OUT / name, index=False, float_format='%.6g'); return o
base = lambda d: fit(d[y], d[h], d.country, d[L])
add('Headline', 'all', base(a))
for c, chk, nm in (('country', 'P5', 'leave_one_country_out.csv'), (L, 'P6', 'leave_one_language_out.csv')):
    o = loo(a, c, nm, base); print(chk, o.coef.min(), o.coef.max(), 'p>=.05:', (o.p >= .05).sum()); print(o.reindex((o.coef - rows[0]['coef']).abs().sort_values(ascending=False).index).head(8))
f = codes(a.country); x = demean(a[h].to_numpy(), f, np.ones(len(a))); a['x2'] = x ** 2
s = a.groupby('country').agg(n=(h, 'size'), languages=(L, 'nunique'), herding_levels=(h, 'nunique'), x2=('x2', 'sum'))
s['share_of_variation'] = s.x2 / s.x2.sum(); s = s.drop(columns='x2').sort_values('share_of_variation', ascending=False)
s.to_csv(OUT / 'where_the_comparison_comes_from.csv', float_format='%.6g')
c = s.herding_levels > 1
print('P7 countries', len(s), 'with variation', c.sum(), 'people in them', s.n[c].sum() / s.n.sum()); print(s.head(10), s.share_of_variation.cumsum().head(12).tolist())
r = base(a); pw = wild(a[y].to_numpy(), a[h].to_numpy(), a.country, a[L]); r['p'] = [pw]; r['lo'] = r['hi'] = [np.nan]
add('P8', 'wild cluster bootstrap by language', r, 'p from 9999 draws')
add('P9', 'clusters by language and country', fit(a[y], a[h], a.country, a[L], cl2=a.country))
add('P10', 'countries weighted equally', fit(a[y], a[h], a.country, a[L], w=1 / a.groupby('country')[h].transform('size')))
top = (a[y] == a[y].max()).astype(float); print('strictest answer share', top.mean())
add('P11', 'strictest answer, yes or no', fit(top, a[h], a.country, a[L]), f'mean {top.mean():.4f}')
i = a[a.country == 'India']; nl = i[L].nunique(); r = fit(i[y], i[h], i.country, i[L])
print(i.groupby(L).agg(n=(h, 'size'), herding=(h, 'first')).assign(m=i.groupby(L)[y].mean()))
if nl < 10: r['p'] = r['lo'] = r['hi'] = [np.nan]
add('P12', 'India only', r, f'{nl} languages')
e = atlas().dropna(subset=['patrilocal', h]); o = loo(e, 'continent', 'patrilocal_leave_one_continent_out.csv', lambda d: fit(d.patrilocal, d[h], d.continent)); print('P13'); print(o)
t = pd.DataFrame(rows); t.to_csv(OUT / 'checks.csv', index=False, float_format='%.6g'); print(t.to_string())
