from data import *; from est import *
g, n = load(); R = []
def add(i, what, y, r): R.append(dict(id=i, check=what, measure=NAMES.get(y, y), **{k: r[k] for k in ('b','se','lo','hi','p','n')}))
ALL = Y + ['index']
for y in Y[:2]: add('P2', 'Standard Welch degrees of freedom', y, gap(g[y], g[Q]))
for y in ALL: add('P9' if y == 'index' else 'P1', 'Difference in means', y, gap(g[y], g[Q], y in Y[:2]))
for y in ALL: add('P3', 'Block effects', y, ols(g, y, [Q], 'block').loc[Q])
for y in ALL: add('P6', 'Control: quota in previous term', y, ols(g, y, [Q, PREV]).loc[Q])
for y in ALL: add('P7', 'Control: three village traits', y, ols(g, y, [Q, 'overall_percent_open_gp', 'pilgrimage_sites', 'number_terms_reservations_women']).loc[Q])
for y in Y[:2]: add('P11', 'Notables as the unit, clustered by council', y, ols(n, y, [Q], cl=ID).loc[Q])
rng = np.random.default_rng(12); reps = 10000; ri = []
for i, cell in (('P4', g.block.to_numpy()), ('P5', (g.block * 10 + g[PREV]).to_numpy())):
    M = redraw(g[Q], cell, reps, rng).astype(float)
    for y in (HEAD, 'index'):
        v = g[y].to_numpy(); r = v - g.groupby(cell)[y].transform('mean').to_numpy()     # gap inside cells: slope with cell effects
        C = np.unique(cell, return_inverse=True)[1]; D = np.eye(C.max() + 1)[C]
        def slope(q): q = q - D @ ((D.T @ q) / D.sum(0)[:, None]); return (r @ q) / np.maximum((q ** 2).sum(0), 1e-12)
        real = slope(g[[Q]].to_numpy(float))[0]; f = slope(M); ri.append(dict(id=i, measure=NAMES.get(y, y), b=real, p=(1 + (abs(f) >= abs(real) - 1e-12).sum()) / (reps + 1), largest_redraw=abs(f).max(), cells_that_vary=int(sum(0 < x < 1 for x in g.groupby(cell)[Q].mean()))))
pd.DataFrame(ri).to_csv(OUT / 'randomisation.csv', index=False)
m = pd.DataFrame(R); p = m[m.id == 'P1'].p.to_numpy(); pd.DataFrame(dict(measure=list(NAMES.values()), p=p, holm=holm(p), bh=bh(p))).to_csv(OUT / 'several_measures.csv', index=False)
L = []
for lv in ('block', 'district'):
    for u in sorted(g[lv].unique()):
        s = g[g[lv] != u]; L += [dict(level=lv, out=u, measure=NAMES.get(y, y), **{k: v for k, v in gap(s[y], s[Q], y == HEAD).items() if k in ('b','se','p','n')}) for y in (HEAD, 'index')]
pd.DataFrame(L).to_csv(OUT / 'one_out.csv', index=False)
g['group'] = np.where(g[Q] == 1, 'quota women', np.where(g.sarpanch_female == 1, 'non-quota women', 'non-quota men')); T = []
for a, b in (('quota women', 'non-quota men'), ('quota women', 'non-quota women'), ('non-quota women', 'non-quota men')):
    s = g[g.group.isin([a, b])]
    for y in ALL: T.append(dict(first=a, second=b, measure=NAMES.get(y, y), **{('first_mean' if k == 'quota' else 'second_mean' if k == 'other' else k): v for k, v in gap(s[y], (s.group == a).astype(int)).items()}))
pd.DataFrame(T).to_csv(OUT / 'three_groups.csv', index=False)
X = ['sarpanch_age', 'sarpanch_education', 'sarpanch_political_experience', 'sarpanch_entered_GP_building', 'sarpanch_gram_sabha_pre_election']; E = []
s = g.dropna(subset=X)
for y in ALL:
    a, b = ols(s, y, [Q]).loc[Q], ols(s, y, [Q] + X).loc[Q]; add('P13', 'Equal background', y, b); E.append(dict(measure=NAMES.get(y, y), raw=a.b, equal_background=b.b, p=b.p, share_left=b.b / a.b, n=b.n))
pd.DataFrame(E).to_csv(OUT / 'equal_background.csv', index=False)
for v, w in ((0, 'women'), (1, 'men')):
    for y in Y[:2]:
        z = n[n.notable_male == v].groupby(ID).agg(y=(y, 'mean'), q=(Q, 'first')); add('P14', f'As judged by {w}', y, gap(z.y, z.q))
r = ols(g, Q, [PREV], 'block').loc[PREV]; R.append(dict(id='P15', check='Earlier quota on current quota, block effects', measure='quota now', **{k: r[k] for k in ('b','se','lo','hi','p','n')}))
pd.DataFrame(R).to_csv(OUT / 'checks.csv', index=False)
for f in ('checks', 'randomisation', 'several_measures', 'one_out', 'three_groups', 'equal_background'): print('\n', f); print(pd.read_csv(OUT / f'{f}.csv').round(4).to_string())
