"""The locked theory test: inflation lived through, and who can name the rate."""
from sample import *
L = []
def log(i, what, b=np.nan, se=np.nan, p=np.nan, n=np.nan, note=''): L.append(dict(id=i, what=what, b=b, se=se, p=p, n=n, note=note))
def one(i, what, r, k, note=''): log(i, what, r.b[k], r.se[k], r.p[k], r.attrs['n'], note)

P = pd.read_csv(os.environ['R16_CPI'], index_col=0, parse_dates=True).Index; P.index = P.index.to_period('M'); I = 100 * np.log(P / P.shift(12)); I = I.loc['1914-01':]
print('largest gap to the inflation series in the package, 1982 on', (I - A.inf).loc['1982-03':'2021-11'].abs().max())
def lived(q, power):
    """Weighted mean of the 12-month rates ending 0, 12, 24 ... months back, to the year of birth; weight ((age - k) / age) ** power."""
    out = {}
    for (m, a) in q[['m', 'age']].drop_duplicates().itertuples(index=False):
        k = np.arange(int(a)); r = I.reindex([m - 12 * int(j) for j in k]).values; w = ((a - k) / a) ** power; g = np.isfinite(r); out[m, a] = (w[g] * r[g]).sum() / w[g].sum() if g.mean() > .95 else np.nan
    return pd.Series([out[k] for k in zip(q.m, q.age)], q.index)
def since18(q):
    out = {}
    for (m, a) in q[['m', 'age']].drop_duplicates().itertuples(index=False): out[m, a] = I.reindex([m - 12 * j for j in range(max(int(a) - 18, 1))]).mean()
    return pd.Series([out[k] for k in zip(q.m, q.age)], q.index)
def fe(x, cols, gs):
    """Takes out weighted group means, one group after the other, until nothing moves."""
    M = x[cols].astype(float).values.copy(); w = x.wt.values; codes = [pd.factorize(x[g])[0] for g in gs]; W = [np.bincount(c, w) for c in codes]
    for _ in range(500):
        old = M.copy()
        for c, q in zip(codes, W):
            for j in range(M.shape[1]): M[:, j] -= (np.bincount(c, w * M[:, j]) / q)[c]
        if len(gs) == 1 or np.abs(M - old).max() < 1e-9: break
    return pd.DataFrame(M, x.index, cols)
def run(x, y='dk', e='lived', gs=('m',), age=True, extra=()):
    k = x.birth.ge(1914) & x[['age', 'income', 'female', 'college', y, e]].notna().all(axis=1) & (x.wt > 0); x = x[k].copy(); x['age1'] = x.age / 10; x['age2'] = x.age1 ** 2; x['inc'] = x.income / 1e4
    X = [e] + (['age1', 'age2'] if age else []) + ['inc', 'female', 'college'] + list(extra); M = fe(x, X + [y], list(gs)); m = ols(M[y], M[X].assign(const=1.0), x.wt)
    n, kk = m['n'], m['k'] + sum(x[g].nunique() - 1 for g in gs); S = m['S']; me = lambda c: (lambda h: len(h) / (len(h) - 1) * h.values.T @ h.values)(pd.DataFrame(S).groupby(c).sum())
    a, b = x.m.astype(str).values, x.birth.values; G = me(a) + me(b) - me(pd.factorize(pd.MultiIndex.from_arrays([a, b]))[0]); df = min(x.m.nunique(), x.birth.nunique()) - 1
    return table(m, (n - 1) / (n - kk) * m['B'] @ G @ m['B'], df), x
for q in (d,): q['lived'] = lived(q[q.birth >= 1914].dropna(subset=['age']), 2).reindex(q.index)
u = u.join(d.lived)
r1, x1 = run(u); one('T1', 'one more point of inflation lived through', r1, 'lived'); log('T1', 'smallest change it could find (2.8 x standard error)', 2.8 * r1.se['lived'])
r2, _ = run(u, gs=('m', 'age'), age=False); one('T2', 'fixed effect for each year of age', r2, 'lived')
for pw in (1, 3): u[f'l{pw}'] = lived(u[u.birth >= 1914].dropna(subset=['age']), pw).reindex(u.index); one('T3', f'power {pw}', run(u, e=f'l{pw}')[0], f'l{pw}')
u['e18'] = since18(u.dropna(subset=['age'])).reindex(u.index); one('T4', 'average since age 18, people of 25 or more', run(u[u.age >= 25], e='e18')[0], 'e18')
one('T5', 'months with inflation below 2.5%', run(u[u.inf < 2.5])[0], 'lived'); one('T5', 'months with inflation of 2.5% or more', run(u[u.inf >= 2.5])[0], 'lived')
one('T6', 'all people, any "don\'t know" on prices', run(d[d.PX1Q1.notna()], y='anydk')[0], 'lived')
one('T7', 'with other "don\'t know" answers as a control', run(u, extra=['other_dk'])[0], 'lived'); one('T7', 'other "don\'t know" answers as the outcome', run(u, y='other_dk')[0], 'lived')
one('T8', 'ages 25 to 75', run(u[u.age.between(25, 75)])[0], 'lived')
sd = np.sqrt(np.average((x1.lived - x1.groupby('m').lived.transform('mean')) ** 2, weights=x1.wt)); log('T9', 'one standard deviation within a month, in points of inflation', sd); log('T9', 'its effect, points of "don\'t know"', sd * r1.b['lived'], sd * r1.se['lived'])
L = pd.DataFrame(L); L.to_csv(os.path.join(OUT, 'theory.csv'), index=False); pd.set_option('display.width', 200, 'display.max_colwidth', 80); print(L.round(4).to_string()); print(r1.round(3))
