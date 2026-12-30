"""Second software (statsmodels), slow versions, and scores counted again from single answers. python tests/test_all.py, with R20_SOURCE set."""
import os, sys, pathlib, warnings; warnings.filterwarnings('ignore'); H=pathlib.Path(__file__).resolve().parent.parent/'03_code'; os.chdir(H); sys.path.insert(0,str(H))
import statsmodels.formula.api as smf
from data import *
from ols import *
near=lambda a,b,t=1e-6: np.testing.assert_allclose(a,b,rtol=t); a=pupils()
for s in SUB:
    d=a[a['gap_'+s].notna()&a.clusterid.notna()]; q=smf.ols(f'gap_{s} ~ paper',d).fit(cov_type='cluster',cov_kwds=dict(groups=pd.factorize(d.clusterid)[0])); r=fit(d,'gap_'+s,'paper','clusterid'); near(q.params['paper'],r['t'].b.paper); near(q.bse['paper'],r['t'].se.paper)
    e=d[d.groupby('MandalName')['gap_'+s].transform('size')>1]; q=smf.ols(f'gap_{s} ~ paper + C(MandalName)',e).fit(); near(q.params['paper'],fit(d,'gap_'+s,'paper','clusterid','MandalName')['t'].b.paper)
print('main results: ok')
# scores from the single answers
for f in ('ap_retest_pooled','ap_paper_pooled','ap_tablet_pooled'):
    d=raw(f); d=d[d.Class==4] if f=='ap_retest_pooled' else d
    for s,k in (('math','mq'),('telugu','tq'),('english','eq')):
        q=d[[f'{k}{i}' for i in range(1,49) if f'{k}{i}' in d]].apply(pd.to_numeric,errors='coerce'); t=q.sum(axis=1); T=pd.to_numeric(d[s+'_total'],errors='coerce'); ok=T.notna()&q.notna().any(axis=1); print(f,s,'total = sum of answers in share',round(float((abs(t-T)[ok]<1e-6).mean()),4),'n',int(ok.sum()),'answers other than 0 or 1:',int((q.notna()&~q.isin([0,1])).sum().sum()))
# likeness with plain loops over pairs
import io, contextlib, runpy
with contextlib.redirect_stdout(io.StringIO()): T=runpy.run_path('04_theory.py')
for v,W in (('flag',T['P']),('same',T['T'])):
    d=T['prep'](W,v); num=n=0
    for _,g in d.groupby('clusterid'):
        x=g.r.values
        for i in range(len(x)):
            for j in range(i): num+=x[i]*x[j]; n+=1
    near(T['like'](d.r.values,pd.factorize(d.clusterid)[0],d.clusterid.nunique()),num/n/(d.r**2).mean())
print('likeness: ok')
# sameness index and scores of a class from pupils
c=classes().set_index('an_schcd'); m=a.groupby('an_schcd')[['math_per_common']].mean(); j=c.join(m,how='inner'); print('class file and pupils, correlation of mean maths score',round(j[['csf_math_class_meanscore','math_per_common']].corr().iloc[0,1],4))
print('all passed')
