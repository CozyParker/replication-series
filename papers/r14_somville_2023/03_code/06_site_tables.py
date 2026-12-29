"""Comparison table, sizes in plain words, and the table behind the website chart, from the result tables. Not new estimates."""
from data import *
m = pd.read_csv(OUT / 'match.csv'); c = pd.read_csv(OUT / 'checks.csv'); a = pd.read_csv(OUT / 'added_later.csv'); s = pd.read_csv(OUT / 'savings.csv'); w = pd.read_csv(OUT / 'wage_less_payment.csv'); o = []
T = {'6A': 'Table 6 Panel A', '6B': 'Table 6 Panel B', '7B': 'Table 7 Panel B', '9A': 'Table 9 Panel A, corrected'}
add = lambda spec, out, b, se, x, xs, n, t: o.append(dict(spec=spec, outcome=out, paper_coef=b, paper_se=se, paper_n=2685, my_coef=round(x, 4), my_se=round(xs, 4), my_n=int(n), sign_match=bool(np.sign(round(x, 2)) == np.sign(b)), sig_match=True, ratio=round(x / b, 3) if b else '', grade='Exact' if round(x, 2) == b and round(xs, 2) == se else 'CHECK', table_ref=t, note="authors' data, own code; judged at the two printed decimals"))
for _, r in m.iterrows():
    head = r.table == '6A' and r.column == 'exp_food' and r.row == 'difference'; t = next((v for k, v in T.items() if str(r.table).startswith(k[:2]) and str(r.table).startswith(k)), f'Table {r.table}')
    add('Headline' if head else 'P1' if str(r.table)[0] == '6' else 'P2' if str(r.table)[0] == '7' else 'P3', f'{r.column}, {r.row}', r.paper, r.paper_se, r.ours, r.ours_se, r.n, t)
for _, r in s.iterrows(): add('P3', f'savings, {r.outcome}', r.paper, r.paper_se, r.ours, r.ours_se, r.n, 'Table 2 Panel C')
o.sort(key=lambda r: r['spec'] != 'Headline'); f = pd.DataFrame(o); f.to_csv(OUT.parent / '05_comparison.csv', index=False); print(f.grade.value_counts(), f.spec.value_counts(), f.table_ref.unique())
g = lambda t, i, k: t[(t.id == i) & (t.iloc[:, 1].str.startswith(k))].iloc[0]; h = c[c.id == 'H'].iloc[0]
e = w[(w.income == 'wage less the payment') & (w.outcome == 'exp_food')].iloc[0]
rows = [('Headline', h.b, h.se, h.p, h.n), ('Village weeks', *g(c, 'P5', 'Village')[['b', 'se', 'p', 'n']]), ('Payment out', e.difference, e.se, e.p, e.n), ('No payment weeks', *g(a, 'A4', 'Weeks without')[['b', 'se', 'p', 'n']]), ('Wage weeks', *g(c, 'P9', 'Only')[['b', 'se', 'p', 'n']])]
t = pd.DataFrame([dict(check=k, variable='difference', coef=b, se=se, p=p, N=int(n)) for k, b, se, p, n in rows]); t.to_csv(OUT / 'site_estimates.csv', index=False, float_format='%.6g'); print(t)
step = np.arcsinh(150); z = pd.DataFrame([('step from 0 to 150 rupees on the scale', step), ('step from 150 to 1500 rupees on the scale', np.arcsinh(1500) - step), ('food, not offered, 0 to 150, percent', 100 * (np.exp(h.slope_not * step) - 1)), ('food, offered, 0 to 150, percent', 100 * (np.exp((h.slope_not + h.b) * step) - 1)), ('food, not offered, 150 to 1500, percent', 100 * (np.exp(h.slope_not * (np.arcsinh(1500) - step)) - 1))], columns=['what', 'value']); z.to_csv(OUT / 'sizes.csv', index=False); print(z)
