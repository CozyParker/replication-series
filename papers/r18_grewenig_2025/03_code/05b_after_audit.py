"""Looks added after the first audit (its ids A2, A6 and B4)."""
from data import *
from est import *
d = build(); L = []
def log(i, what, b=np.nan, se=np.nan, p=np.nan, n=np.nan): L.append(dict(id=i, what=what, b=b, se=se, p=p, n=n))
def one(i, what, r, k): log(i, what, r.b[k], r.se[k], r.p[k], r.attrs['n'])
S = {'all': d, 'girls': d[d.female == 1], 'boys': d[d.female == 0]}
# C2 information (one or both) against the control group alone: first answer, later answer, change, for those who came back
for s, q in S.items():
    k = q[(q.back == 1) & ((q['info'] == 1) | (q.treat == 0))].copy(); k['fall'] = k.own_later - k.own
    for y in ('own', 'own_later', 'fall'): one('C2', f'{s}, information against control alone: {y}', reg(k, y, ['treat'] + CX), 'treat')
# C6 the two halves by risk; the index of the wish to meet expectations, with three groups of people as the authors, and with four
g = S['girls'].copy(); g['hi'] = (g.risk >= g.risk.median()) * 1.; g['th'] = g.treat * g.hi; one('C6', 'girls, treated x risk median or above', reg(g, 'own', ['treat', 'th', 'hi'] + CX), 'th')
one('C6', 'the same, with separate controls in each half', reg(g.assign(**{f'h{c}': g.hi * g[c] for c in CX}), 'own', ['treat', 'th', 'hi'] + CX + [f'h{c}' for c in CX]), 'th')
for n, c in ((3, 'conform3'), (4, 'conform')): g['z'] = ((g[c] - d[c].mean()) / d[c].std()).fillna(0); g['tz'] = g.treat * g.z; one('C6', f'girls, treated x wish to meet expectations ({n} groups of people), without risk', reg(g, 'own', ['treat', 'tz', 'z'] + CX), 'tz')
# C4 girls against boys with common controls
d['tf'] = d.treat * d.female
for y in ('own', 'gap'): one('C4', f'girls minus boys, common controls, {y}', reg(d, y, ['treat', 'tf'] + CX), 'tf')
L = pd.DataFrame(L); L.to_csv(os.path.join(OUT, 'after_audit.csv'), index=False); pd.set_option('display.width', 200, 'display.max_colwidth', 110); print(L.round(4).to_string(index=False))
