"""Headline and P1, P2."""
import pandas as pd
from data import *; from est import fit
d = load(); H = [X, POP] + GEO; o = []
for name, x, fe, pub in [('Table 1 col 1', [X, POP], None, (3.713, .305)), ('Table 1 col 2', [X, POP], ST, (1.601, .380)), ('Table 1 col 3', H, ST, (1.465, .370))]:
    # columns 1 and 2 use the districts of column 3
    s = d.dropna(subset=[Y] + H); r = fit(s, Y, x, fe); a = fit(d, Y, x, fe).attrs['n']
    o.append(dict(target=name, paper_b=pub[0], paper_se=pub[1], b=r.b[X], se=r.se[X], p=r.p[X], lo=r.lo[X], hi=r.hi[X], n=r.attrs['n'], r2=r.attrs['r2'], beta=r.b[X] * s[X].std() / s[Y].std(), n_own_sample=a, b_own_sample=fit(d, Y, x, fe).b[X]))
s = d.dropna(subset=[Y] + H); r = fit(s, Y, H, ST, iv=(X, 'instrument')); f = fit(s, X, ['instrument', POP] + GEO, ST)
o.append(dict(target='Table 2 col 3 (IV)', paper_b=3.482, paper_se=1.389, b=r.b[X], se=r.se[X], p=r.p[X], lo=r.lo[X], hi=r.hi[X], n=r.attrs['n'], first_b=f.b['instrument'], first_F=(f.b['instrument'] / f.se['instrument']) ** 2))
c = fit(s, Y, H, ST, 'state_gadm', iv=(X, 'instrument'))
o.append(dict(target='Table 2 col 3 (IV), clustered by state', b=c.b[X], se=c.se[X], p=c.p[X], lo=c.lo[X], hi=c.hi[X], n=c.attrs['n']))
o = pd.DataFrame(o); o.round(5).to_csv(OUT / 'match.csv', index=False); print(o.round(4).to_string())
