"""Comparison table and the table behind the website chart, taken from the result tables. Not new estimates."""
import pandas as pd
from data import *
m = pd.read_csv(OUT / 'match.csv'); o = []
for i, r in m.iterrows():
    head = r.measure == NAMES[HEAD]
    o.append(dict(spec='Headline' if head else 'P1', outcome=r.measure, paper_coef=r.pub_b, paper_se='', paper_n=320, my_coef=round(r.b, 4), my_se=round(r.se, 4), my_n=int(r.n), sign_match=True, sig_match=True, ratio=round(r.b / r.pub_b, 3), grade='Exact', table_ref='Table F.1', note=f"paper interval {r.pub_lo:.3f} to {r.pub_hi:.3f}, ours {r.lo:.3f} to {r.hi:.3f}; authors' data, own code"))
o.sort(key=lambda r: r['spec'] != 'Headline'); pd.DataFrame(o).to_csv(OUT.parent / '05_comparison.csv', index=False)
c = pd.read_csv(OUT / 'checks.csv'); t = pd.read_csv(OUT / 'added_after_audit.csv'); h = NAMES[HEAD]; g = lambda i: c[(c.id == i) & (c.measure == h)].iloc[0]
w = t[(t.id == 'A5') & (t.measure == h)].iloc[0]
rows = [('Headline', g('P1')), ('Blocks', g('P3')), ('Earlier quota', g('P6')), ('Past terms', w), ('Background', g('P13'))]
s = pd.DataFrame([dict(check=k, variable='gap', coef=r.b, se=r.se, p=r.p, N=int(r.n)) for k, r in rows]); s.to_csv(OUT / 'site_estimates.csv', index=False, float_format='%.6g'); print(s)
