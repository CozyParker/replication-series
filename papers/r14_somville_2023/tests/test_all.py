"""Second software and slow, separate versions. python tests/test_all.py with R14_RAW set. Needs statsmodels."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / '03_code'))
import statsmodels.formula.api as smf
from statsmodels.stats.multitest import multipletests as mt
from data import *
d, s = load(); near = lambda a, b, t=1e-5: np.testing.assert_allclose(a, b, rtol=t); CH = pd.read_csv(OUT / 'checks.csv'); TH = pd.read_csv(OUT / 'theory.csv')
d['y'] = np.arcsinh(d.exp_food); d['wT'] = d.w * d['T']; d['hh'] = d.hh.astype(int)
def reg(f, d, var):
    """Coefficient from statsmodels; error put on the scale of Stata's xtreg (household effects not counted)."""
    m = smf.ols(f + ' + C(hh)', d).fit(cov_type='cluster', cov_kwds=dict(groups=d.hh), use_t=True); n, k = m.nobs, m.df_model + 1; k2 = k - d.hh.nunique() + 1
    return m.params[var], m.bse[var] * np.sqrt((n - k) / (n - k2))
h = CH[CH.id == 'H'].iloc[0]; near(reg('y ~ w + wT + C(week)', d, 'wT'), [h.b, h.se]); print('headline ok')
p = d[d.wage > 0]; r = CH[(CH.id == 'P9')].iloc[0]; near(reg('y ~ w + wT + C(week)', p, 'wT'), [r.b, r.se]); print('wage weeks ok')
d['have'] = 1; q = d[['hh', 'week', 'have']].assign(week=d.week + 1); e = d.drop(columns='have').merge(q, on=['hh', 'week'], how='left'); e['have'] = e.have.fillna(0)
assert (e[e.have == 1].wage >= 150).all() and (e[e.have == 1].wage_rsp >= 150).all() and (e[e.wage == 0].have == 0).all() and e.have.sum() == 2068; print('payment facts ok')
e['x'] = np.arcsinh(e.wage - 150 * e.have); e['xT'] = e.x * e['T']; r = pd.read_csv(OUT / 'wage_less_payment.csv').query("income == 'wage less the payment' and outcome == 'exp_food'").iloc[0]; near(reg('y ~ x + xT + C(week)', e, 'xT'), [r.difference, r.se]); print('payment out ok')
d['wk'] = d.week / 10; d['a'], d['b'], d['c'] = d.w * d.wk, d.wT * d.wk, d['T'] * d.wk; r = TH[TH.id == 'T1'].iloc[0]; near(reg('y ~ w + wT + a + b + c + C(week)', d, 'b'), [r.b, r.se]); print('T1 ok')
v = pd.read_csv(OUT / 'several.csv'); near(v.holm, mt(v.p, method='holm')[1]); near(v.bh, mt(v.p, method='fdr_bh')[1]); print('Holm, BH ok')
# new draws of the offer: slow loop, other seed, effects taken out by repeated demeaning, plain numpy
rng = np.random.default_rng(77); H = d.groupby('hh')[['village', 'female', 'T']].first(); hi = d.hh.to_numpy(); wi = d.week.astype(int).to_numpy()
def dm(x):
    x = pd.Series(np.asarray(x, float))
    for _ in range(60): x = x - x.groupby(hi).transform('mean'); x = x - x.groupby(wi).transform('mean')
    return x.to_numpy()
y, w = dm(d.y), dm(d.w)
def f(T): z = dm(d.w * pd.Series(hi).map(T).to_numpy()); return np.linalg.lstsq(np.column_stack([z, w]), y, rcond=None)[0][0]
near(f(H['T']), h.b, 1e-4)
def new():
    T = H['T'].copy()
    for _, i in H.groupby(['village', 'female']).groups.items(): T[i] = rng.permutation(T[i].to_numpy())
    return T
D = np.array([f(new()) for _ in range(300)]); print('slow draws: share as large', np.mean(np.abs(D) >= abs(h.b)), 'middle 95%', np.quantile(D, [.025, .975])); assert np.mean(np.abs(D) >= abs(h.b)) < .03
print('all passed')
