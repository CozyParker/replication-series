"""Comparison table and the table behind the website chart, taken from the result tables. Not new estimates."""
import pandas as pd
from data import *
m = pd.read_csv(OUT / 'match.csv').set_index('target'); o = []
for spec, t in (('Headline', 'Table 1 col 3'), ('P1', 'Table 1 col 1'), ('P1', 'Table 1 col 2'), ('P2', 'Table 2 col 3 (IV)')):
    r = m.loc[t]; iv = 'IV' in t; se = r.se * ((660 - 46) / 660) ** .5 if iv else r.se; ref = t.replace(' (IV)', '')
    o.append(dict(spec=spec, outcome=ref, paper_coef=r.paper_b, paper_se=r.paper_se, paper_n=660, my_coef=round(r.b, 5), my_se=round(se, 5), my_n=int(r.n), sign_match=True, sig_match=True, ratio=round(r.b / r.paper_b, 3), grade='Exact', table_ref=ref,
        note="authors' data file, own code" + ('; standard error without the small-sample factor, as the default of ivreg2' if iv else '')))
    assert abs(r.b - r.paper_b) < 6e-4 and abs(se - r.paper_se) < 6e-4
pd.DataFrame(o).to_csv(OUT.parent / '05_comparison.csv', index=False)
c = pd.read_csv(OUT / 'checks.csv').set_index('check'); q = pd.read_csv(OUT / 'one_state_out.csv').set_index('left_out')
rows = [('Headline', c.loc['Headline, clustered by state']), ('Later battles', c[(c.id == 'P8') & (c['var'] == X)].iloc[0]), ('Old population', c.loc['Population density in 1000 in its place']), ('No north-west', c.loc['Without the north-west'])]
s = [dict(check=k, variable='exposure', coef=r.b, se=r.se_state, p=r.p_state, N=int(r.n)) for k, r in rows]
u = q.loc['Uttar Pradesh']; s.append(dict(check='No Uttar Pradesh', variable='exposure', coef=u.b, se=(u.hi - u.lo) / 2 / 2.036933, p=u.p_state, N=660 - int(u.districts)))
pd.DataFrame(s).to_csv(OUT / 'site_estimates.csv', index=False, float_format='%.6g'); print(pd.DataFrame(s))
