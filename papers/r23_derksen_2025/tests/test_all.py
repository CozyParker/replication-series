"""Second software (statsmodels). python tests/test_all.py, with R23_SOURCE set."""
import os, sys, pathlib, warnings; warnings.filterwarnings('ignore'); H=pathlib.Path(__file__).resolve().parent.parent/'03_code'; os.chdir(H); sys.path.insert(0,str(H))
import statsmodels.api as sm
from data import *
near=lambda a,b,t=1e-5: np.testing.assert_allclose(a,b,rtol=t)
X=G+X2; A=sm.add_constant(d[X].astype(float)); keep=prep(A.values); A=A.iloc[:,keep]; r=fit(d,'h_test',X)
for s in ('HC1','HC3'):
    q=sm.OLS(d.h_test,A).fit(cov_type=s,use_t=True); f=fit(d,'h_test',X,s)['t']
    for g in G: near([q.params[g],q.bse[g],q.pvalues[g]],[f.b[g],f.se[g],f.p[g]])
q=sm.OLS(d.h_test,A).fit(cov_type='cluster',cov_kwds=dict(groups=d.date_interview.astype('int64')),use_t=True); f=fit(d,'h_test',X,'cluster','date_interview')['t']; near([q.params.Aonly,q.bse.Aonly],[f.b.Aonly,f.se.Aonly]); near(q.rsquared_adj,r['ar2']); print('statsmodels: ok')
t=pd.read_csv(OUT+'theory.csv').iloc[0]; B=A.assign(Z=d.Z,**{g+'Z':d[g]*d.Z for g in G}); q=sm.OLS(d.h_test,B).fit(cov_type='HC1',use_t=True); near([q.params.AonlyZ,q.bse.AonlyZ,q.pvalues.AonlyZ],[t.coef,t.se,t.p],2e-3); print('theory test: ok')
c=pd.read_csv(OUT+'checks.csv'); near(c.coef[c.what=='no controls'].iloc[0],d.h_test[d.arm==1].mean()-d.h_test[d.arm==0].mean(),1e-3); print('all passed')
