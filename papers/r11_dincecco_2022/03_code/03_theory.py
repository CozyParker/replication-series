"""Tests T1 to T5 of 07_theory_plan.md."""
import numpy as np, pandas as pd
from data import *; from est import fit, wild
H = [X, POP] + GEO; d = load().dropna(subset=[Y] + H + ['indirect']).copy(); d['product'] = d[X] * d.indirect; d['direct_x'] = d[X] * (1 - d.indirect)
x = [X, 'product', 'indirect'] + H[1:]; o = []
def add(t, l, r, k): o.append(dict(test=t, label=l, b=r.b[k], se=r.se[k], p=r.p[k], lo=r.lo[k], hi=r.hi[k], n=r.attrs['n'], states=r.attrs['G']))
r = fit(d, Y, x, ST, ST); add('T1', 'Exposure x indirect rule', r, 'product'); se = r.se['product']
o.append(dict(test='T2', label='Wild cluster bootstrap p for the product', p=wild(d, Y, x, 'product'), n=len(d)))
s = fit(d, Y, ['direct_x', 'product', 'indirect'] + H[1:], ST, ST); add('T3', 'Slope, direct rule', s, 'direct_x'); add('T3', 'Slope, indirect rule', s, 'product')
f = load().dropna(subset=[Y] + H + ['lnhyde1000']); add('T4', 'Exposure on ln(population density in 1000)', fit(f, X, ['lnhyde1000'] + GEO, ST, ST), 'lnhyde1000')
o = pd.DataFrame(o); o.round(5).to_csv(OUT / 'theory.csv', index=False); print(o.round(4).to_string()); print('smallest product found with 80% power:', 2.8 * se)
q = pd.DataFrame([dict(left_out=s, b=(z := fit(d[d[ST] != s], Y, x, ST, ST)).b['product'], p=z.p['product']) for s in sorted(d[ST].unique())])
q.round(5).to_csv(OUT / 'theory_one_state_out.csv', index=False); print('T5', q.b.min(), q.b.max(), q[q.p < .05].values.tolist())
