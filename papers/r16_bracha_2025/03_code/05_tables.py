"""05_comparison.csv in the common format, and the rows for the chart on the website."""
import pandas as pd, os
from data import OUT
m = pd.read_csv(os.path.join(OUT, 'match.csv')); t = pd.read_csv(os.path.join(OUT, 'table2.csv'), index_col=0); h = t[(t.column == 1) & (t.index == 'inf')].iloc[0]
R = [dict(spec='Headline', outcome='share who cannot name the inflation rate, one more point of inflation', paper_coef=-.958, paper_se=.265, paper_n=477, my_coef=round(h.b, 4), my_se=round(h.se, 4), my_n=477, sign_match=True, sig_match=True,
          ratio=round(h.b / -.958, 3), grade='Exact', table_ref='Table 2, column 1', note='raw survey file and own code; judged at three decimals')]
for r in m[~((m.table == '2') & m.what.isin(['inflation, b, column 1', 'inflation, se, column 1', 'observations, column 1']))].itertuples():
    R.append(dict(spec='P1', outcome=r.what, paper_coef=r.printed, my_coef=round(r.ours, 4), sign_match=bool((r.printed >= 0) == (round(r.ours, r.digits) >= 0)), ratio=round(r.ours / r.printed, 3) if r.printed else '', grade='Exact' if r.match == 'Exact' else 'Close', table_ref=f'Table {r.table}'.replace('-', '.'), note='judged at the printed digits'))
cols = 'spec outcome paper_coef paper_se paper_n my_coef my_se my_n sign_match sig_match ratio grade table_ref note'.split()
R = pd.DataFrame(R).reindex(columns=cols).astype({'paper_n': 'Int64', 'my_n': 'Int64'}); R.to_csv(os.path.join(OUT, '..', '05_comparison.csv'), index=False); print(len(m), 'printed numbers,', (m.match == 'Exact').sum(), 'match')
c = pd.read_csv(os.path.join(OUT, 'checks.csv')); a = pd.read_csv(os.path.join(OUT, 'added_later.csv'))
S = [('Headline', c, 'headline'), ('Trend', c, 'straight time trend'), ('Curve', c, 'quadratic time trend'), ('Changes', c, 'changes over 12 months'), ('From 2002', c, '2002-01 to 2021-11'), ('Before 1993', c, '1982-03 to 1992-12'), ('Euro area', c, 'Euro area aggregate'), ('Euro area, curve', a, 'Euro area aggregate, quadratic trend')]
S = pd.DataFrame([dict(check=k, variable='inflation', coef=round(f[f.what == w].b.iloc[0], 4), se=round(f[f.what == w].se.iloc[0], 4), p=round(f[f.what == w].p.iloc[0], 4), N=int(f[f.what == w].n.iloc[0])) for k, f, w in S]); S.to_csv(os.path.join(OUT, 'site_estimates.csv'), index=False); print(S.to_string())
