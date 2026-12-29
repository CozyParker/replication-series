"""Second software and hand-built checks. python tests/test_all.py with R12_RAW set."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / '03_code'))
import statsmodels.formula.api as smf
from data import *; from est import *
g, n = load(); near = lambda a, b, t=1e-6: np.testing.assert_allclose(a, b, rtol=t)
for y in Y:                                                        # Welch test from scipy
    r = gap(g[y], g[Q]); w = stats.ttest_ind(g[y][g[Q] == 1].dropna(), g[y][g[Q] == 0].dropna(), equal_var=False); near([r['p'], r['df']], [w.pvalue, w.df])
print('eight measures ok')
g['idx'] = g['index']; g['prod'] = g[Q] * g[PREV]
m = smf.ols(f'idx ~ prod + {Q} + {PREV} + C(block)', g).fit(cov_type='HC2', use_t=True); a = ols(g, 'index', ['prod', Q, PREV], 'block'); near([a.b['prod'], a.se['prod'], a.p['prod']], [m.params['prod'], m.bse['prod'], m.pvalues['prod']]); print('T1 ok')
d = n.dropna(subset=[HEAD]); m = smf.ols(f'{HEAD} ~ {Q}', d).fit(cov_type='cluster', cov_kwds=dict(groups=d[ID]), use_t=True); a = ols(n, HEAD, [Q], cl=ID); near([a.b[Q], a.se[Q]], [m.params[Q], m.bse[Q]]); print('P11 ok')
from statsmodels.stats.multitest import multipletests as mt
p = pd.read_csv(OUT / 'several_measures.csv'); near(p.holm, mt(p.p, method='holm')[1]); near(p.bh, mt(p.p, method='fdr_bh')[1]); print('Holm, BH ok')
# randomisation test for the headline: slow loop, other seed, full regression each time
rng = np.random.default_rng(5); B = pd.get_dummies(g.block, drop_first=True).to_numpy(float); y = g[HEAD].to_numpy(); q = g[Q].to_numpy(float); f = lambda q: np.linalg.lstsq(np.column_stack([q, np.ones(len(q)), B]), y, rcond=None)[0][0]
def draw():
    z = q.copy()
    for b in g.block.unique(): i = np.where(g.block == b)[0]; z[i] = rng.permutation(z[i])
    return z
t0 = abs(f(q)); s = np.mean([abs(f(draw())) >= t0 for _ in range(3000)]); print('randomisation p, slow version', s); assert s < .005
# product, randomisation: slow version with statsmodels-free regression
c = (g.block * 10 + g[PREV]).to_numpy(); pv = g[PREV].to_numpy(float); yy = g['index'].to_numpy(); W = np.column_stack([np.ones(len(q)), pv, B]); b0 = ols(g, 'index', [Q, PREV], 'block').loc[Q, 'b']
def tt(q, y): A = np.column_stack([q * pv, q, W]); V = np.linalg.pinv(A.T @ A); b = V @ A.T @ y; e = y - A @ b; return b[0] / np.sqrt(e @ e / (len(y) - A.shape[1]) * V[0, 0])
def draw2():
    z = q.copy()
    for k in np.unique(c): i = np.where(c == k)[0]; z[i] = rng.permutation(z[i])
    return z
t0 = abs(tt(q, yy)); D = [draw2() for _ in range(2000)]; s = np.mean([abs(tt(z, yy - b0 * q + b0 * z)) >= t0 for z in D]); print('T2, slow version', s); assert abs(s - .608) < .04
print('all passed')
