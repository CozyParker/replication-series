"""Second software (statsmodels) and slow versions. python tests/test_all.py, with R18_SOURCE set."""
import sys, pathlib, warnings; warnings.filterwarnings('ignore'); sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / '03_code'))
import statsmodels.api as sm, statsmodels.formula.api as smf
from statsmodels.miscmodels.ordinal_model import OrderedModel
from data import *
from est import *
d = build(); near = lambda a, b, t=1e-6: np.testing.assert_allclose(a, b, rtol=t); g = d[d.female == 1].reset_index(drop=True); g['tR'] = g.treat * g.R; X = [x for x in CX if g[x].std() > 0]
f = ' + '.join(X)
for y in ('own', 'gap'): q = smf.ols(f'{y} ~ treat + {f}', g).fit(cov_type='HC1'); r = reg(g, y, ['treat'] + CX); near(q.params['treat'], r.b.treat); near(q.bse['treat'], r.se.treat, 1e-4)
print('Table 1, girls: ok')
q = smf.ols(f'own ~ treat + tR + {f}', g).fit(cov_type='HC1'); t = pd.read_csv(os.path.join(OUT, 'theory.csv')).set_index('what'); near(q.params['tR'], t.b['girls, own hours: treat_R']); near(q.bse['tR'], t.se['girls, own hours: treat_R'], 1e-3); print('theory test: ok')
b = g[g.back == 1]; q = smf.ols(f'own_later ~ treat + {f}', b).fit(cov_type='HC1'); c = pd.read_csv(os.path.join(OUT, 'checks.csv')).drop_duplicates('what').set_index('what'); near(q.params['treat'], c.b['girls who came back, own_later: treated'], 1e-5); print('follow-up: ok')
o = OrderedModel(g.own, g[['treat'] + X].astype(float), distr='logit').fit(method='bfgs', disp=0, maxiter=2000); near(o.params['treat'], c.b['girls, ordered logit'], 1e-2); print('ordered logit: ok', o.params['treat'], o.bse['treat'], c.se['girls, ordered logit'])
# answers read one person at a time
raw = pd.read_stata(f'{SRC}/data/Hauptbefragung_zumKunden_mitBIK_weighted.dta', convert_categoricals=False).set_index('i_TID'); dup = raw.index[raw.index.duplicated()]
for r in d[~d.id.isin(dup)].iloc[::7].itertuples():
    x = raw.loc[r.id]; v = 'abcd'[int(x.abcd) - 1]; assert r.own == (x['FQ03' + v] - 1) * 10 and r.partner == (x['FQ03' + v + '1'] - 1) * 10 and r.risk == x.s24A1_1 - 1 and r.treat == (v != 'd') and r.female == (x.s01 == 1)
print('answers: ok'); print('all passed')
