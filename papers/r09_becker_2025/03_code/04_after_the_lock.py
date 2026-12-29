"""Looks added after the results were seen. NOT in 01_identification.md; labelled so everywhere."""
import numpy as np, pandas as pd
from data import wvs, atlas, OUT
from ols import fit, wild
w = wvs(); y, h, L = 'std_abortion_disapproval', 'std_herding', 'ethnologue_name'
a = w.dropna(subset=[y, 'age', 'female']); rows = []
S, K, A = a.country == 'South Africa', a.country == 'Kazakhstan', a[L] == 'Afrikaans'
for n, m in (('without South Africa and Kazakhstan', ~S & ~K), ('without Kazakhstan', ~K), ('South Africa only', S), ('Kazakhstan only', K),
             ('South Africa without Afrikaans and English', S & ~a[L].isin(['Afrikaans', 'English'])),
             ('without South Africa', ~S), ('without the Afrikaans language', ~A),   # bootstrap asked for by the audit
             ('all countries, South Africa without Afrikaans and English', ~(S & a[L].isin(['Afrikaans', 'English'])))):
    d = a[m]; r = fit(d[y], d[h], d.country, d[L]); g = d[L].nunique()
    rows.append(dict(spec=n, coef=r['b'][0], se=r['se'][0], p=r['p'][0] if g >= 10 else np.nan, lo=r['lo'][0] if g >= 10 else np.nan, hi=r['hi'][0] if g >= 10 else np.nan, n=r['n'], languages=g,
                     bootstrap_p=wild(d[y].to_numpy(), d[h].to_numpy(), d.country, d[L]) if g >= 10 else np.nan))
t = pd.DataFrame(rows); t.to_csv(OUT / 'after_the_lock.csv', index=False, float_format='%.6g'); print(t.to_string())
g = a[S | K].groupby(['country', L]).agg(n=(h, 'size'), herding=(h, 'mean'), disapproval=(y, 'mean')).reset_index()
g = g[g.n >= 50]; g.to_csv(OUT / 'two_countries_by_language.csv', index=False, float_format='%.6g'); print(g)
# asked for by the audit: insistence on virginity (Table 1 column 4) without one continent at a time
e = atlas().dropna(subset=['insistence_on_virginity', h]); o = []
for c in ['none'] + sorted(e.continent.unique()):
    d = e[e.continent != c]; r = fit(d.insistence_on_virginity, d[h], d.continent); o.append((c, r['b'][0], r['se'][0], r['p'][0], r['n']))
o = pd.DataFrame(o, columns=['left_out', 'coef', 'se', 'p', 'n']); o.to_csv(OUT / 'virginity_leave_one_continent_out.csv', index=False, float_format='%.6g'); print(o)
# added by the audit: every country counted equally, without South Africa, and which countries that version rests on
z = a[~S]; r = fit(z[y], z[h], z.country, z[L], w=1 / z.groupby('country')[h].transform('size'))
v = ((a[h] - a.groupby('country')[h].transform('mean')) ** 2).groupby(a.country).mean(); v = (v / v.sum()).sort_values(ascending=False)
q = pd.DataFrame([dict(item='estimate without South Africa', value=r['b'][0], se=r['se'][0], p=r['p'][0])] + [dict(item='share: ' + c, value=s) for c, s in v.head(5).items()] + [dict(item='share: these five', value=v.head(5).sum())])
q.to_csv(OUT / 'countries_equal.csv', index=False, float_format='%.6g'); print(q)
