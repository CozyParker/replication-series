"""Second software (statsmodels) and slow versions. python tests/test_all.py, with R22_SOURCE set."""
import os, sys, pathlib, warnings; warnings.filterwarnings('ignore'); H=pathlib.Path(__file__).resolve().parent.parent/'03_code'; os.chdir(H); sys.path.insert(0,str(H))
import statsmodels.formula.api as smf
from data import *
near=lambda a,b,t=1e-6: np.testing.assert_allclose(a,b,rtol=t)
for y in Y:
    d=M.dropna(subset=[y])
    for f,x in (('mps+mpu',['mps','mpu']),('mps+mpu+lag+inter',['mps','mpu','lag','inter'])):
        for s in ('HC0','HC1','HC3'):
            q=smf.ols(f'{y}~{f}',d).fit(cov_type=s,use_t=True); r=fit(M,y,x,s)['t'].loc['mpu']; near([q.params.mpu,q.bse.mpu,q.pvalues.mpu],[r.b,r.se,r.p],1e-5)
    q=smf.ols(f'{y}~mps+mpu',d).fit(cov_type='HAC',cov_kwds=dict(maxlags=4),use_t=True); near(q.bse.mpu,fit(M,y,['mps','mpu'],'NW')['t'].se.mpu,1e-5)
print('statsmodels: ok')
# theory: the difference rise minus fall as one coefficient
d=M.assign(rise=M.mpu.clip(lower=0)); q=smf.ols('sp~mps+rise+mpu',d).fit(cov_type='HC0',use_t=True); t=pd.read_csv(OUT+'theory.csv').iloc[0]; near([q.params.rise,q.bse.rise,q.pvalues.rise],[t['diff'],t.diff_se,t.diff_p],1e-3)
# the two daily files and the regression file hold the same changes
j=M.join(D[['y5','y10','sp','vix','mpu']],rsuffix='_d'); [near(j[c].values,j[c+'_d'].values,1e-4) for c in ('y5','y10','sp','vix')]; print('daily file: ok')
# the headline: partial regression by hand
r=lambda v: v-np.polyval(np.polyfit(M.mps,v,1),M.mps); u=r(M.mpu); near((u*r(M.y10)).sum()/(u**2).sum(),fit(M,'y10',['mps','mpu'])['t'].b.mpu); print('all passed')
