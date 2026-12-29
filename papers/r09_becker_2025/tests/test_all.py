"""Second implementation and unit checks. Run: python tests/test_all.py (needs R09_RAW)."""
import sys, pathlib, numpy as np, pandas as pd, statsmodels.api as sm
P = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(P / '03_code'))
from data import wvs, OUT
from ols import fit, wild
w = wvs(); y, h, L = 'std_abortion_disapproval', 'std_herding', 'ethnologue_name'
a = w.dropna(subset=[y, 'age', 'female'])
def full(d, X):
    C = pd.get_dummies(d.country).to_numpy(float)
    m = sm.OLS(d[y].to_numpy(), np.column_stack([X, C])).fit(cov_type='cluster', cov_kwds=dict(groups=pd.factorize(d[L])[0]), use_t=True)
    return m.params[0], m.bse[0], m.pvalues[0]
def same(x, z, tol=1e-5): assert np.allclose(x, z, rtol=tol), (x, z)
M = pd.read_csv(OUT / 'match.csv'); C = pd.read_csv(OUT / 'checks.csv'); T = pd.read_csv(OUT / 'theory.csv')
same(full(a, a[[h]].to_numpy()), M.loc[0, ['coef', 'se', 'p']].astype(float)); print('headline: statsmodels agrees')
u = a.dropna(subset=['urban'])
same(full(u, np.column_stack([u[h] * u.urban, u[h], u.urban])), T.loc[0, ['coef', 'se', 'p']].astype(float)); print('theory T1: statsmodels agrees')
d = a[a.country != 'South Africa']; o = pd.read_csv(OUT / 'leave_one_country_out.csv').set_index('left_out')
same(full(d, d[[h]].to_numpy()), o.loc['South Africa', ['coef', 'se', 'p']].astype(float)); print('without South Africa: statsmodels agrees')
# bootstrap: slow direct version on simulated data against the fast one
rng = np.random.default_rng(1); n = 600; g = rng.integers(0, 12, n); f = rng.integers(0, 5, n); x = rng.normal(size=12)[g]; z = rng.normal(size=12)[g] * .5 + rng.normal(size=n)
def tstat(yy): r = fit(yy, x, f, g); return r['b'][0] / r['se'][0]
v = np.array([-np.sqrt(1.5), -1, -np.sqrt(.5), np.sqrt(.5), 1, np.sqrt(1.5)]); W = np.random.default_rng(20261229).choice(v, (499, 12))
mu = pd.Series(z).groupby(f).transform('mean').to_numpy(); t0 = tstat(z)
slow = (1 + sum(abs(tstat(mu + W[i][g] * (z - mu))) >= abs(t0) for i in range(499))) / 500
# the fast version draws with codes in order of appearance, so compare with matching codes
gg = pd.factorize(g)[0]; slow = (1 + sum(abs(tstat(mu + W[i][gg] * (z - mu))) >= abs(t0) for i in range(499))) / 500
assert abs(slow - wild(z, x, f, g, reps=499)) < 1e-9; print('bootstrap: fast and direct versions agree', slow)
import hashlib
for line in (P / 'LOCK.txt').read_text().splitlines()[1:]:
    s, n_ = line.split(); assert hashlib.sha256((P / n_).read_bytes()).hexdigest() == s
print('locked files unchanged')
