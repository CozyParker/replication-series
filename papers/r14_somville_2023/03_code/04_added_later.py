"""Looks added after the results: what are the weeks without a wage, and how much rests on them?"""
from data import *; from est import *
d, s = load(); d['y'] = np.arcsinh(d.exp_food); have = set(zip(d.hh, d.week)); rows = []
d['prev'] = [(a, b - 1) in have for a, b in zip(d.hh, d.week)]; d['zero'] = d.wage == 0; d['pay'] = d.wage == 150
t = d.groupby(['prev', 'T']).agg(weeks=('y', 'size'), no_wage=('zero', 'sum'), exactly_150=('pay', 'sum')).reset_index(); t.to_csv(OUT / 'zero_weeks.csv', index=False); print(t)


def go(i, nm, m, x=None, y=None):
    e = d[m].copy(); e['x'] = d.w if x is None else x; e['yy'] = d.y if y is None else y; e = e[e.groupby('hh').hh.transform('size') > 1]
    r = ols(e, e.yy, np.column_stack([e.x, e.x * e['T']])); b, se, p = lin(r, [1, 1]); c = r['crit']
    rows.append(dict(id=i, look=nm, b=r['b'][1], se=r['se'][1], p=r['p'][1], lo=r['b'][1] - c * r['se'][1], hi=r['b'][1] + c * r['se'][1], not_offered=r['b'][0], not_offered_p=r['p'][0], offered=b, offered_p=p, n=r['n']))


al = d.y.notna(); f = d.exp_food > 0
go('A1', 'Without the 22 weeks with no food spending', f)
go('A2', 'Without the first interview of each household', d.interview_number > 1)
go('A3', 'Weeks with an interview the week before', d.prev)
go('A4', 'Weeks without an interview the week before', ~d.prev)
net = np.arcsinh(np.where(d.wage >= 150, d.wage - 150, d.wage)); go('A5', 'Wage less 150 rupees', al, pd.Series(net, d.index))
go('A6', 'Only weeks with a wage above 150', d.wage > 150)
go('A7', 'Only weeks with a wage, without zero-food weeks', (d.wage > 0) & f)
go('A8', 'Weeks with a wage of 0 or 150 only', d.zero | d.pay)
go('A9', 'Amounts plus 1, logarithm', al, np.log(d.wage + 1), np.log(d.exp_food + 1))
for v in ('kj_food', 'exp_tot', 'exp_perishable'): go('A10', f'Only weeks with a wage: {v}', d.wage > 0, None, np.arcsinh(d[v]))
go('A11', 'Account net flow, only weeks with a wage', d.wage > 0, None, np.arcsinh(d.deposit_week - d.withdrawal_week))
go('A11', 'Account net flow, wage less 150', al, pd.Series(net, d.index), np.arcsinh(d.deposit_week - d.withdrawal_week))
r = pd.DataFrame(rows)
# the mark for a week without a wage, on its own
z = d.zero.astype(float)
for nm, m in (('all weeks', al), ('without the 22 zero-food weeks', f)):
    e = d[m]; q = ols(e, e.y, np.column_stack([z[m], z[m] * e['T']])); print('no-wage week,', nm, q['b'].round(3), q['se'].round(3), q['p'].round(4))
    r.loc[len(r)] = dict(id='A12', look=f'Week without a wage against other weeks, {nm}', b=q['b'][1], se=q['se'][1], p=q['p'][1], not_offered=q['b'][0], not_offered_p=q['p'][0], n=q['n'])
# first week in which the balance could pay for a week of food
o = d[d['T'] == 1]; b = o[o.zero]; x = dict(offered_weeks_without_wage=len(b), with_money_in_account=int((b.balance > 0).sum()), withdrew_that_week=int((b.withdrawal_week > 0).sum())); print(x)
g = d.groupby(['T', pd.cut(d.wage, [-1, 0, 150, 500, 1000, 2000, 1e6], labels=['0', '1-150', '151-500', '501-1000', '1001-2000', '>2000'])], observed=True).agg(weeks=('y', 'size'), median_food=('exp_food', 'median'), mean_asinh_food=('y', 'mean')).reset_index(); g.to_csv(OUT / 'food_by_wage.csv', index=False)
pd.DataFrame([x]).to_csv(OUT / 'no_wage_weeks_account.csv', index=False)
r.to_csv(OUT / 'added_later.csv', index=False); pd.set_option('display.width', 250); print(r.round(4).to_string())
