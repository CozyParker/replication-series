"""P4 to P17: the planned checks of the headline."""
from data import *; from est import *
d, s = load(); Q = basis(d); y = np.arcsinh(d.exp_food).to_numpy(); T = d['T'].to_numpy(); w = d.w.to_numpy(); rows = []


def put(i, nm, r, j=1, **k): rows.append(dict(id=i, check=nm, b=r['b'][j], se=r['se'][j], p=r['p'][j], lo=r['b'][j] - r['crit'] * r['se'][j], hi=r['b'][j] + r['crit'] * r['se'][j], slope_not=r['b'][0], n=r['n'], groups=r['G'], **k)); return r


XT = lambda x, t: np.column_stack([x, x * t])
H = put('H', 'Headline', ols(d, y, XT(w, T), Q=Q))
# P4 new draws of the offer: partial out fixed effects and wage, then the statistic for every draw
D = redraw(d, 10000, 14); QW = np.column_stack([Q, (lambda v: v / np.linalg.norm(v))(w - Q @ (Q.T @ w))])
yr = y - QW @ (QW.T @ y); Z = D * w[:, None]; Z -= QW @ (QW.T @ Z); st = (Z.T @ yr) / (Z ** 2).sum(0)
np.save(OUT / 'draws_headline.npy', st.astype('float32')); c = int((np.abs(st) >= abs(H['b'][1]) - 1e-12).sum())
rows.append(dict(id='P4', check='New draws of the offer, 10,000', b=H['b'][1], p=(c + 1) / 10001, n=2685, extra=f'{c} of 10,000 as large; middle 95% {np.percentile(st, 2.5):.4f} to {np.percentile(st, 97.5):.4f}'))
d['vw'] = d.village * 100 + d.week
put('P5', 'Village by week effects', ols(d, y, XT(w, T), fe=('hh', 'vw')))
r = put('P6', 'Errors by village', ols(d, y, XT(w, T), Q=Q, cl='village'))
# wild cluster bootstrap by village, null imposed, Webb weights
yy = y - Q @ (Q.T @ y); X = r['X']; x1 = X[:, [0]]; b0 = np.linalg.lstsq(x1, yy, rcond=None)[0]; f0 = x1 @ b0; u0 = yy - f0; g = pd.factorize(d.village)[0]
A = np.linalg.inv(X.T @ X); webb = np.array([-np.sqrt(1.5), -1, -np.sqrt(.5), np.sqrt(.5), 1, np.sqrt(1.5)]); rng = np.random.default_rng(14)
def tstat(v):
    v = v - Q @ (Q.T @ v); b = A @ X.T @ v; u = v - X @ b; S = np.zeros((17, 2)); np.add.at(S, g, X * u[:, None]); V = A @ S.T @ S @ A; return b[1] / np.sqrt(V[1, 1])
t0 = tstat(yy); tb = np.array([tstat(f0 + u0 * webb[rng.integers(0, 6, 17)][g]) for _ in range(9999)])
rows.append(dict(id='P6', check='Wild cluster bootstrap by village', b=H['b'][1], p=((np.abs(tb) >= abs(t0)).sum() + 1) / 10000, n=2685, groups=17))
cut = lambda v: np.minimum(v, np.percentile(v, 99))
put('P7', 'Rupees per rupee, cut at 99%', ols(d, cut(d.exp_food), XT(cut(d.wage), T), Q=Q))
put('P7', 'Rupees per rupee, not cut', ols(d, d.exp_food, XT(d.wage, T), Q=Q))
for k in (100, 1000): put('P8', f'Amounts in units of {k} rupees', ols(d, np.arcsinh(d.exp_food / k), XT(np.arcsinh(d.wage / k), T), Q=Q))
m = d.wage > 0; e = d[m]; put('P9', 'Only weeks with a wage', ols(e, y[m], XT(w[m], T[m])))
z = (~m).to_numpy(float); r = put('P9', 'Wage, with weeks without a wage marked apart', ols(d, y, np.column_stack([w, w * T, z, z * T]), Q=Q))
rows.append(dict(id='P9', check='  mark for a week without a wage', b=r['b'][3], se=r['se'][3], p=r['p'][3], slope_not=r['b'][2], n=2685, groups=201))
m = (d.wage > 0) & (d.exp_food > 0); e = d[m]; put('P10', 'Logarithms, both above zero', ols(e, np.log(e.exp_food), XT(np.log(e.wage), T[m])))
for v in ('wage', 'income'): low = (d[v] < d.groupby('hh')[v].transform('median')).astype(float); put('P11', f'{v} below own median', ols(d, y, XT(low, T), Q=Q))
one = []
for k in ('village', 'hh'):
    for i in sorted(d[k].unique()): m = d[k] != i; r = ols(d[m], y[m], XT(w[m], T[m])); one.append(dict(left_out=k, id=i, b=r['b'][1], p=r['p'][1]))
one = pd.DataFrame(one); one[['left_out', 'b', 'p']].sort_values(['left_out', 'b']).to_csv(OUT / 'one_out.csv', index=False)
for k, q in one.groupby('left_out'): rows.append(dict(id='P12', check=f'One {k} out', lo=q.b.min(), hi=q.b.max(), p=q.p.max(), extra=f'{(q.p >= .05).sum()} of {len(q)} not significant'))
t = pd.read_csv(OUT / 'match.csv'); q = t[(t.table == '6A') & (t.row == 'difference')].sort_values('p').reset_index(drop=True); i = np.arange(1, 9)
q['holm'] = np.minimum(1, np.maximum.accumulate(q.p * (9 - i))); q['bh'] = np.minimum(1, np.minimum.accumulate((q.p * 8 / i)[::-1])[::-1]); q[['column', 'ours', 'p', 'holm', 'bh']].to_csv(OUT / 'several.csv', index=False)
# P14, P15: is the wage alike, are interviews alike
h = d.groupby('hh').agg(T=('T', 'first'), village=('village', 'first'), female=('female', 'first'), mean_wage=('wage', 'mean'), zero=('wage', lambda v: (v == 0).mean()), only150=('wage', lambda v: (v == 150).mean()), spread=('w', 'std'), spread_rs=('wage', 'std'), interviews=('w', 'size')).reset_index()
bal = []
for v in ('mean_wage', 'zero', 'only150', 'spread', 'spread_rs', 'interviews'):
    hh = h.dropna(subset=[v]); Qh = basis(hh, ('village', 'female')); a = hh['T'].to_numpy(float); a = a - Qh @ (Qh.T @ a); yv = hh[v].to_numpy(float); yv = yv - Qh @ (Qh.T @ yv); b = a @ yv / (a @ a); u = yv - a * b; k = Qh.shape[1] + 1; se = np.sqrt((a ** 2 * u ** 2).sum()) / (a @ a) * np.sqrt(len(hh) / (len(hh) - k)); bal.append(dict(what=v, not_offered=hh[hh['T'] == 0][v].mean(), difference=b, se=se, p=2 * stats.t.sf(abs(b / se), len(hh) - k)))
wk = sorted(d.week.unique()); nx = {a: b for a, b in zip(wk[:-1], wk[1:]) if b == a + 1}; have = set(zip(d.hh, d.week)); e = d[d.week.isin(nx)].copy(); e['miss'] = [(a, nx[b]) not in have for a, b in zip(e.hh, e.week)]; r = ols(e, e.miss.astype(float), XT(e.w, e['T'])); bal.append(dict(what='missed next week on wage, x offered', not_offered=r['b'][0], difference=r['b'][1], se=r['se'][1], p=r['p'][1]))
bal = pd.DataFrame(bal); bal.to_csv(OUT / 'groups_alike.csv', index=False)
# P16 this week and last week
L = d.set_index(['hh', 'week']).w; d['wl'] = [L.get((a, b - 1), np.nan) for a, b in zip(d.hh, d.week)]; e = d.dropna(subset=['wl']); r = ols(e, np.arcsinh(e.exp_food), np.column_stack([e.w, e.w * e['T'], e.wl, e.wl * e['T']]))
for nm, cc in (('This week, x offered', [0, 1, 0, 0]), ('Last week, x offered', [0, 0, 0, 1]), ('Both weeks added, x offered', [0, 1, 0, 1]), ('Both weeks added, not offered', [1, 0, 1, 0])): b, se, p = lin(r, cc); rows.append(dict(id='P16', check=nm, b=b, se=se, p=p, n=r['n'], groups=r['G']))
for f, nm in ((1, 'Women respondents'), (0, 'Men respondents')): m = d.female == f; put('P17', nm, ols(d[m], y[m], XT(w[m], T[m])))
c = pd.DataFrame(rows); c.to_csv(OUT / 'checks.csv', index=False); pd.set_option('display.width', 250); print(c.round(4).to_string()); print(q[['column', 'ours', 'p', 'holm', 'bh']].round(4)); print(bal.round(4).to_string())
