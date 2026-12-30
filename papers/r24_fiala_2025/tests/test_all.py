"""Second software (statsmodels) and a slow jackknife-free check of the survey errors. python tests/test_all.py, with R24_SOURCE set."""
import os, sys, pathlib, warnings; warnings.filterwarnings('ignore'); H=pathlib.Path(__file__).resolve().parent.parent/'03_code'; os.chdir(H); sys.path.insert(0,str(H))
import statsmodels.api as sm
from data import *
near=lambda a,b,t=1e-5: np.testing.assert_allclose(a,b,rtol=t)
def pair(X,y='missdays'):
    s=d.dropna(subset=[y]+X); s=s[s.w>0]; q=sm.WLS(s[y],sm.add_constant(s[X].astype(float)),weights=s.w).fit(); f=fit(s,y,X,strata=False); near(q.params[X],f['t'].b[X])
    A=sm.add_constant(s[X].astype(float)); g=s[SCH].nunique(); n,k=A.shape; c=q.get_robustcov_results('cluster',groups=s[SCH].astype(int),use_correction=True); near(np.array(c.bse)[1:]/np.sqrt((n-1)/(n-k)),f['t'].se[X],1e-4); return s
pair(['treatment','base_days_absent']); pair(['treatment','T','BT','base_days_absent']); print('weighted least squares, errors by school: ok')
s=d.dropna(subset=['status_drop','treatment']); s=s[s.w>0]; q=sm.GLM(s.status_drop,sm.add_constant(s[['treatment']]),family=sm.families.Binomial(),freq_weights=s.w).fit(); f=glm(d,'status_drop',['treatment'],'logit'); near(q.params['treatment'],f['t'].b['treatment']); print('logit: ok')
s=d.dropna(subset=['missdays','treatment','base_days_absent']); s=s[s.w>0]; q=sm.GLM(s.missdays,sm.add_constant(s[['treatment','base_days_absent']]),family=sm.families.Poisson(),freq_weights=s.w).fit(); f=glm(d,'missdays',['treatment','base_days_absent'],'poisson'); near(q.params['treatment'],f['t'].b['treatment']); print('Poisson: ok')
m=pd.read_csv(OUT+'match.csv'); assert m.match.all() and len(m)==1016 and m.table.nunique()==16 and (m.table=='A.5').sum()==13; print('1,016 of 1,016 printed numbers in 16 tables')
import hashlib
L=open('../LOCK.txt').read()
for f in ('01_identification.md','07_theory_plan.md'): assert hashlib.sha256(open('../'+f,'rb').read()).hexdigest() in L
print('locked files unchanged'); print('all passed')
