"""Checks the estimator on made-up data with a known effect, and against linearmodels."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / '03_code'))
import numpy as np, pandas as pd
from rd import iv, anderson_rubin
rng = np.random.default_rng(1); n = 12000
x = rng.integers(-83, 84, n).astype(float); t = (x >= 0)*1.; g = rng.integers(0, 150, n); u = rng.normal(size=n)
road = (rng.uniform(size=n) < .2 + .22*t + .05*(u > 0))*1.
d = pd.DataFrame(dict(x=x, t=t, g=g, road=road, left=x*(1-t), right=x*t, w=1-abs(x)/84,
    y=.5 - .1*road + .001*x + .05*u + .02*rng.normal(size=150)[g]))
def test_known_effect():
    r = iv(d, 'y', ['road'], ['t'], ['left', 'right'], 'g', 'w').iloc[0]; assert abs(r.b + .1) < 3*r.se
    lo, hi = anderson_rubin(d, 'y', 'road', 't', ['left', 'right'], 'g', 'w'); assert lo < r.b < hi
def test_matches_linearmodels():
    from linearmodels.iv import IV2SLS
    ex = pd.concat([d[['left', 'right']], pd.get_dummies(d.g, dtype=float)], axis=1); ex.columns = ex.columns.astype(str)
    m = IV2SLS(d.y, ex, d.road, d.t, weights=d.w).fit(cov_type='robust')
    r = iv(d, 'y', ['road'], ['t'], ['left', 'right'], 'g', 'w').iloc[0]
    assert abs(m.params['road'] - r.b) < 1e-8 and abs(m.std_errors['road'] - r.se) < 1e-8
