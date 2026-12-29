"""Second software, a slow version, and the authors' own data build. python tests/test_all.py, with R15_SOURCE and R15_WORK set. Needs statsmodels."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / '03_code'))
import statsmodels.formula.api as smf
from statsmodels.stats.multitest import multipletests
from sample import *
near = lambda a, b, t=1e-8: np.testing.assert_allclose(a, b, rtol=t)
CH = pd.read_csv(os.path.join(OUT, 'checks.csv')); TH = pd.read_csv(os.path.join(OUT, 'theory.csv')); AD = pd.read_csv(os.path.join(OUT, 'added_later.csv'))
# 1. our build against the authors' built file, woman by woman
a = pd.read_csv(os.path.join(SOURCE, '..', 'clean', 'gateway_reg.csv'), low_memory=False).set_index('hid').loc[g.hid]
for ours, theirs in (('start2', 'r2_tu_start'), ('accept2', 'r2_accept_job'), ('more', 'r2_less_flex_r1'), ('other', 'r2_more_flex_r1'), ('never', 'ws1_a13_resp_empl_never'), ('start1', 'r1_tu_start'), ('hindu', 'ws1_a9_religion_hindu')):
    assert (g[ours].values.astype(float) == a[theirs].values.astype(float)).all(), ours
print('data build equal, woman by woman')
# 2. statsmodels with dummies
x = never.assign(step1=np.where(never.more == 1, never.step - 1, 0.0), fell=never.accept2 - never.start2)
def sm(y, rhs, v, x=x):
    m = smf.ols(f'{y} ~ {rhs} + C(r2) + C(strata_control)', x).fit(cov_type='HC1', use_t=True); return m.params[v], m.bse[v], m.pvalues[v]
q = lambda f, w: f[f.what == w].iloc[0][['b', 'se', 'p']].astype(float).values
near(sm('start2', 'more + other', 'more'), q(CH, 'first job more flexible, never worked, chosen controls no'), 1e-6)
near(sm('start2', 'more + other + step1', 'step1'), q(TH, 'one more step, never worked'), 1e-6)
near(sm('accept2', 'more + other', 'more'), q(AD, 'said yes, never worked'), 1e-6)
near(sm('fell', 'more + other', 'more'), q(AD, 'said yes, did not start, never worked'), 1e-6); print('statsmodels ok')
m = smf.ols('start2 ~ more + other + C(r2) + C(strata_control)', x).fit(cov_type='HC3', use_t=True); near([m.params['more'], m.bse['more']], q(CH, 'standard errors HC3 (cautious in small groups)')[:2], 1e-6); print('HC3 ok')
t = pd.read_csv(os.path.join(OUT, 'table2.csv')); assert (t.ours - t.authors_code).abs().max() < 1e-10 and (t.ours_se - t.authors_code_se).abs().max() < 1e-10; print("Table II equals the authors' code")
w = t[(t.controls == 'no') & (t.group != 'all')]; near(sorted(multipletests(w.ours_p, method='holm')[1]), sorted(CH[CH.id == 'P17'].p), 1e-6); print('Holm ok')
# 3. slow redraws, other seed: whole regression each time
rng = np.random.default_rng(99); base = reg(never).b['more']; S = []
for _ in range(300):
    z = never.copy(); z['r1'] = z.groupby('strata_control').r1.transform(lambda s: rng.permutation(s.values)); S.append(reg(rows(z)).b['more'])
S = np.array(S); print('slow draws: share as large', (abs(S) >= abs(base)).mean(), 'middle 95%', np.quantile(S, [.025, .975])); assert (abs(S) >= abs(base)).mean() < .06
print('all passed')
