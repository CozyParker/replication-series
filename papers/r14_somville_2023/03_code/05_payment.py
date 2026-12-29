"""Added after the results: the interview payment of 150 rupees and the weekly wage."""
from data import *; from est import *
d, s = load(); have = set(zip(d.hh, d.week)); d['prev'] = [(a, b - 1) in have for a, b in zip(d.hh, d.week)]; d['y'] = np.arcsinh(d.exp_food); Q = basis(d); T = d['T'].to_numpy()
rows = []; A = lambda k, v: rows.append(dict(fact=k, value=v))
A('weeks', len(d)); A('weeks with an interview the week before', int(d.prev.sum())); A('  of these: lowest wage', d[d.prev].wage.min()); A('  of these: wage zero', int((d[d.prev].wage == 0).sum())); A('  of these: wage from 1 to 149', int(d[d.prev].wage.between(1, 149).sum())); A('  of these: wage exactly 150', int((d[d.prev].wage == 150).sum())); A("  of these: respondent's own wage exactly 150", int((d[d.prev].wage_rsp == 150).sum())); A("  of these: respondent's own wage below 150", int((d[d.prev].wage_rsp < 150).sum()))
n = d[~d.prev]; A('weeks without an interview the week before', len(n)); A('  of these: wage zero', int((n.wage == 0).sum())); A('  of these: wage from 1 to 149', int(n.wage.between(1, 149).sum())); A('  of these: wage exactly 150', int((n.wage == 150).sum())); A('  of these: first interview of the household', int((n.interview_number == 1).sum())); A('  of these: week 21, first after the break', int((n.week == 21).sum()))
A('weeks without a wage: first interview', int(((d.wage == 0) & (d.interview_number == 1)).sum())); A('weeks without a wage: week 21, not first interview', int(((d.wage == 0) & (d.week == 21) & (d.interview_number > 1)).sum())); A('weeks without a wage: other', int(((d.wage == 0) & (d.week != 21) & (d.interview_number > 1)).sum()))
f = pd.DataFrame(rows); f.to_csv(OUT / 'payment_facts.csv', index=False); print(f.to_string())
d['earned'] = np.where(d.prev, d.wage - 150, d.wage); d['earned_inc'] = np.where(d.prev, d.income - 150, d.income); print('lowest earned', d.earned.min(), d.earned_inc.min(), 'zero earned share', (d.earned == 0).mean())
out = []
for x, nm in (('earned', 'wage less the payment'), ('earned_inc', 'total income less the payment')):
    v = np.arcsinh(d[x]).to_numpy()
    for c in FOODS + ['kj_food', 'kj_perishable', 'kj_nonperishable']:
        r = ols(d, np.arcsinh(d[c]), np.column_stack([v, v * T]), Q=Q); b, se, p = lin(r, [1, 1]); out.append(dict(income=nm, outcome=c, not_offered=r['b'][0], not_offered_se=r['se'][0], not_offered_p=r['p'][0], difference=r['b'][1], se=r['se'][1], p=r['p'][1], lo=r['b'][1] - r['crit'] * r['se'][1], hi=r['b'][1] + r['crit'] * r['se'][1], offered=b, offered_se=se, offered_p=p, n=r['n']))
# both parts together: got the payment last week or not, and earnings
v = np.arcsinh(d.earned).to_numpy(); q = d.prev.to_numpy(float); r = ols(d, d.y, np.column_stack([q, q * T, v, v * T]), Q=Q); both = []
for nm, c in (('payment the week before, not offered', [1, 0, 0, 0]), ('payment, difference', [0, 1, 0, 0]), ('payment, offered', [1, 1, 0, 0]), ('earnings, not offered', [0, 0, 1, 0]), ('earnings, difference', [0, 0, 0, 1]), ('earnings, offered', [0, 0, 1, 1])): b, se, p = lin(r, c); both.append(dict(part=nm, b=b, se=se, p=p))
m = (d.interview_number > 1); e = d[m]; r = ols(e, e.y, np.column_stack([q[m], q[m] * T[m], v[m], v[m] * T[m]]))
for nm, j in (('payment, difference, without first interviews', 1), ('earnings, difference, without first interviews', 3)): both.append(dict(part=nm, b=r['b'][j], se=r['se'][j], p=r['p'][j]))
both = pd.DataFrame(both); both.to_csv(OUT / 'payment_and_earnings.csv', index=False); t = pd.DataFrame(out); t.to_csv(OUT / 'wage_less_payment.csv', index=False)
D = redraw(d, 10000, 14); u = Q @ (Q.T @ v); vv = v - u; QW = np.column_stack([Q, vv / np.linalg.norm(vv)]); yr = d.y.to_numpy() - QW @ (QW.T @ d.y.to_numpy()); Z = D * v[:, None]; Z -= QW @ (QW.T @ Z); st = (Z.T @ yr) / (Z ** 2).sum(0); b = t.difference[5]; c = int((np.abs(st) >= abs(b)).sum()); print('new draws, wage less payment:', c, 'of 10,000 as large')
pd.DataFrame([dict(b=b, as_large=c, p=(c + 1) / 10001)]).to_csv(OUT / 'wage_less_payment_draws.csv', index=False)
w0 = d.wage.to_numpy(float)
for nm, x in (('rupees, cut at 99%', np.minimum(d.earned, d.earned.quantile(.99))),): r = ols(d, np.minimum(d.exp_food, d.exp_food.quantile(.99)), np.column_stack([x, x * T]), Q=Q); print(nm, r['b'], r['se'], r['p'])
pd.set_option('display.width', 250); print(t.round(3).to_string()); print(both.round(4))
