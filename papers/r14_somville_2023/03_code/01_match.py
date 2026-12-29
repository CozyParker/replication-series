"""P1 to P3: Table 6, Table 7 Panel B, Table 9 Panel A column 1, Table 2 Panel C."""
import re
from data import *; from est import *
d, s = load(); Q = basis(d); rows = []
P6 = {'A': [(.04, .01, -.05, .02, -.01, .01), (.02, .02, -.02, .02, 0, .02), (.04, .03, -.05, .04, 0, .03), (.01, .03, .02, .04, .02, .03), (.03, .01, -.03, .02, 0, .01), (.04, .01, -.05, .02, -.01, .01), (.05, .01, -.05, .02, 0, .01), (.03, .02, -.03, .03, 0, .02)],
      'B': [(.04, .01, -.04, .02, 0, .01), (.03, .02, -.02, .02, .01, .01), (.07, .03, -.05, .04, .02, .03), (.13, .03, -.01, .05, .11, .04), (.06, .01, -.03, .02, .03, .02), (.05, .01, -.05, .02, 0, .01), (.05, .01, -.04, .02, .01, .01), (.04, .02, -.02, .03, .01, .02)]}
P7 = [(.10, .03, -.11, .04, -.01, .02), (.08, .03, -.09, .03, -.01, .02), (.09, .06, -.02, .07, .07, .06)]


def add(table, y, col, x, pub):
    r = ols(d, y, np.column_stack([d[x], d[x] * d['T']]), Q=Q)
    vals = [(r['b'][0], r['se'][0], r['p'][0]), (r['b'][1], r['se'][1], r['p'][1]), lin(r, [1, 1])]
    for i, nm in enumerate(('not offered', 'difference', 'offered')):
        rows.append(dict(table=table, column=col, row=nm, paper=pub[2 * i], paper_se=pub[2 * i + 1], ours=vals[i][0], ours_se=vals[i][1], p=vals[i][2], n=r['n']))


for pan, x in (('A', 'w'), ('B', 'inc')):
    for c, pub in zip(FOODS, P6[pan]): add('6' + pan, np.arcsinh(d[c]), c, x, pub)
for c, pub in zip(('kj_food', 'kj_perishable', 'kj_nonperishable'), P7): add('7B', np.arcsinh(d[c]), c, 'w', pub)
add('9A', np.arcsinh(d.deposit_week - d.withdrawal_week), 'account net flow', 'w', (0, .01, .07, .03, .08, .03))
t = pd.DataFrame(rows); t['same_b'] = (t.paper - t.ours).abs() <= .00501; t['same_se'] = (t.paper_se - t.ours_se).abs() <= .00501
t.to_csv(OUT / 'match.csv', index=False); print(t.round(4).to_string()); print(t.groupby('table')[['same_b', 'same_se']].agg(['sum', 'size']))
# Table 2 Panel C: level regressions, village and week effects
ap = d[['sav_acct_hh', 'sav_coop_hh', 'sav_post_hh']].sum(axis=1); gg = d[['sav_group_hh', 'sav_guarded']].sum(axis=1)
liq = d.balance.fillna(0) + ap + gg + d.sav_cash.fillna(0)
bl = d.bl_sav_bcsa_hh.fillna(0) + (d.bl_sav_acct_post_hh + d.bl_sav_coop_hh).fillna(0) + d[['bl_sav_group_hh', 'bl_sav_guarded']].sum(axis=1) + d.bl_sav_cash.fillna(0)
out = []
for nm, y, b0, pub in (('account', d.balance, d.bl_sav_bcsa_hh, (2.77, .25)), ('all liquid', liq, bl, (.48, .19))):
    X = np.column_stack([d['T'], d.female] + ([np.arcsinh(b0)] if b0.std() > 0 else [])); r = ols(d, np.arcsinh(y), X, fe=('village', 'week'))
    out.append(dict(outcome=nm, paper=pub[0], paper_se=pub[1], ours=r['b'][0], ours_se=r['se'][0], p=r['p'][0], n=r['n']))
pd.DataFrame(out).to_csv(OUT / 'savings.csv', index=False); print(pd.DataFrame(out).round(3))
