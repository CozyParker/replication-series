"""Rows for the charts on the website, from the saved results."""
from data import *
t = pd.read_csv(os.path.join(OUT, 'table2.csv')); c = pd.read_csv(os.path.join(OUT, 'checks.csv')); a = pd.read_csv(os.path.join(OUT, 'added_later.csv'))
R = []
def put(name, r, n=None): R.append(dict(check=name, variable='difference', coef=round(float(r.b), 6), se=round(float(r.se), 6), p=round(float(r.p), 4), N=int(r.n if n is None else n)))
pick = lambda f, what: f[f.what == what].iloc[0]
h = t[(t.group == 'never') & (t.controls == 'yes') & (t.row == 'more flexible first')].iloc[0]
put('Headline', h.rename({'ours': 'b', 'ours_se': 'se', 'ours_p': 'p'}))
put('Said yes', pick(a, 'said yes, never worked, chosen controls')); put('Fell away', pick(a, 'said yes, did not start, never worked, chosen controls'))
put('Fell away, other first jobs', pick(a, 'said yes, did not start, never worked, equal or less flexible first, chosen controls'))
for k, w in (('Had worked', 'worked'), ('All women', 'all')):
    put(k, t[(t.group == w) & (t.controls == 'yes') & (t.row == 'more flexible first')].iloc[0].rename({'ours': 'b', 'ours_se': 'se', 'ours_p': 'p'}))
put('Other first jobs', t[(t.group == 'never') & (t.controls == 'yes') & (t.row == 'equal or less')].iloc[0].rename({'ours': 'b', 'ours_se': 'se', 'ours_p': 'p'}))
put('Without no-children jobs', pick(c, 'without second job Child'))
R = pd.DataFrame(R); R.to_csv(os.path.join(OUT, 'site_estimates.csv'), index=False); print(R.to_string())
