"""ADDED AFTER THE RESULTS. Do official scores still show which schools are behind? And small counts used in the text."""
from data import *; from ols import *
import warnings; warnings.filterwarnings('ignore')
rng=np.random.default_rng(5); a=pupils(); O=[]; g=a[a.matched]
c=['an_schcd']; m=lambda s:g.dropna(subset=['gap_'+s]).groupby('an_schcd').agg(off=(s+'_per_common','mean'),re=(f'retest_{s}_per_common','mean'),n=('paper','size'),paper=('paper','first'),cl=('clusterid','first'))
for s in SUB:
    d=m(s); d=d[d.n>=5]; f=lambda x:np.corrcoef(x.off,x.re)[0,1]
    r={k:f(d[d.paper==k]) for k in (0,1)}
    D=[]
    G={k:[w for _,w in d[d.paper==k].groupby('cl')] for k in (0,1)}
    for _ in range(2000): D.append([f(pd.concat([G[k][i] for i in rng.integers(len(G[k]),size=len(G[k]))])) for k in (0,1)])
    D=np.array(D); q=lambda v:np.quantile(v,[.025,.975]).round(3).tolist()
    O.append(dict(subject=s,tablet=r[0],tablet_ci=q(D[:,0]),paper=r[1],paper_ci=q(D[:,1]),diff=r[0]-r[1],diff_ci=q(D[:,0]-D[:,1]),schools_tablet=(d.paper==0).sum(),schools_paper=(d.paper==1).sum(),sd_off_tablet=d[d.paper==0].off.std(),sd_off_paper=d[d.paper==1].off.std(),sd_re_tablet=d[d.paper==0].re.std(),sd_re_paper=d[d.paper==1].re.std()))
o=pd.DataFrame(O); o.to_csv('../04_outputs/added_later.csv',index=False); print(o.round(3).T.to_string())
c=classes(); 
for s,e in zip(SUB,['math','telugu','eng']): print(s,c.groupby('tabletdata')[f'csf_{e}_class_meanscore'].agg(['mean','std']).round(2).values.tolist())
g=g.dropna(subset=['gap_math']); import numpy.linalg as L
x=np.column_stack([np.ones(len(g)),g.paper]); b=L.lstsq(x,g.gap_math,rcond=None)[0]; e=g.gap_math-x@b; I=L.inv(x.T@x); print('robust se without clusters',np.sqrt(np.diag(I@(x.T@(x*(e**2).values[:,None]))@I)), 'means',g.groupby('paper')[['math_per_common','retest_math_per_common','gap_math']].mean().round(2).to_dict())
z=info(); print('moved schools',(z.Tablet!=z.Tablet_a).sum()); d=a.merge(z[['an_schcd','Tablet','Tablet_a']].rename(columns=dict(Tablet='lot',Tablet_a='vil')),on='an_schcd'); print('all pupils: by lot', {s:fit(d.assign(L=1-d.lot),s+'_per_common','L','clusterid')['t'].loc['L',['b','se']].round(2).tolist() for s in SUB}, 'given differs from village rule, schools', d[d.vil!=1-d.paper].an_schcd.nunique(),'pupils who sat',len(a),'schools',a.an_schcd.nunique())
# how far off are single schools, and does the error go with the cluster?
from scipy import stats
R=[]
g=a[a.matched]
for s in SUB:
    d=g.dropna(subset=['gap_'+s]).copy(); o_,r_=s+'_per_common',f'retest_{s}_per_common'; w=d.groupby('an_schcd'); d['oo']=d[o_]-w[o_].transform('mean'); d['rr']=d[r_]-w[r_].transform('mean')
    t=m(s); t=t[t.n>=5]; t['gap']=t.off-t.re
    for k,nm in ((0,'tablet'),(1,'paper')):
        x=t[t.paper==k]; y=d[d.paper==k]; cc=x.groupby('cl').gap; two=x[cc.transform('size')>1]; ms=two.groupby('cl').gap; k0=ms.size(); msb=(k0*(ms.mean()-two.gap.mean())**2).sum()/(len(k0)-1); msw=((two.gap-ms.transform('mean'))**2).sum()/(len(two)-len(k0)); n0=(len(two)-(k0**2).sum()/len(two))/(len(k0)-1)
        F=msb/msw; sh=[]; 
        for _ in range(4999):
            u=two.assign(gap=rng.permutation(two.gap.values)); q=u.groupby('cl').gap; b=(k0*(q.mean()-u.gap.mean())**2).sum()/(len(k0)-1); wi=((u.gap-q.transform('mean'))**2).sum()/(len(u)-len(k0)); sh.append(b/wi)
        R.append(dict(subject=s,test=nm,schools=len(x),mean_gap=x.gap.mean(),sd_gap=x.gap.std(),mean_abs_gap=x.gap.abs().mean(),mean_abs_after_mean=(x.gap-x.gap.mean()).abs().mean(),within10=(x.gap.abs()<=10).mean(),pupils_corr_within_school=np.corrcoef(y.oo,y.rr)[0,1],corr_all=np.corrcoef(y[o_],y[r_])[0,1],icc_gap=(msb-msw)/(msb+(n0-1)*msw),p_icc=(1+(np.array(sh)>=F).sum())/5000,clusters2=len(k0)))
r=pd.DataFrame(R); r.to_csv('../04_outputs/added_later_schools.csv',index=False); print(r.round(3).T.to_string())
