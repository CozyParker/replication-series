"""ADDED AFTER THE RESULTS, second part: why are tablet schools of one cluster alike; how far off are single tablet schools; the first lot."""
import runpy, io, contextlib
with contextlib.redirect_stdout(io.StringIO()): T_=runpy.run_path('04_theory.py')
from data import *; from ols import *
import warnings; warnings.filterwarnings('ignore')
globals().update({k:T_[k] for k in ('prep','shuffle','P','T','c')}); O=[]
def put(what,r): ob,D,n,k=r; O.append(dict(what=what,b=ob,p=(1+(abs(D-D.mean())>=abs(ob-D.mean())).sum())/(1+len(D)),chance=D.mean(),n=n,clusters=k))
put('tablet, sameness, shuffles within block and kind of school',shuffle(prep(T,'same'),['mandal','private']))
for nm,w in (('paper',P),('tablet',T)):
    w=w.dropna(subset=['same','score']).copy(); X=np.column_stack([np.ones(len(w)),w.score,w.score**2]); w['rest']=w.same-X@np.linalg.lstsq(X,w.same,rcond=None)[0]; put(nm+', sameness with the class score held equal',shuffle(prep(w,'rest'),'stratum'))
a=pupils(); g=a[a.matched]; z=info().set_index('an_schcd'); 
g['lot']=1-g.an_schcd.map(z.Tablet); O.append(dict(what='schools with matched pupils whose test differs from the first lot',b=g[g.lot!=g.paper].an_schcd.nunique(),n=g.an_schcd.nunique()))
for s in SUB:
    t=fit(g,'gap_'+s,'lot','clusterid'); m=t['t'].loc['lot']; O.append(dict(what=f'{s}: gap by the first lot',b=m.b,se=m.se,p=m.p,lo=m.lo,hi=m.hi,n=t['n'],clusters=t['G']))
    d=g.dropna(subset=['gap_'+s]).groupby('an_schcd').agg(gap=('gap_'+s,'mean'),n=('paper','size'),paper=('paper','first'),cl=('clusterid','first'),re=(f'retest_{s}_per_common','mean'),off=(s+'_per_common','mean')); d=d[d.n>=5]
    for k,nm in ((0,'tablet'),(1,'paper')):
        x=d[d.paper==k]; O+= [dict(what=f'{s}, {nm} schools: median distance from the retest',b=x.gap.abs().median(),n=len(x)),dict(what=f'{s}, {nm} schools: more than 10 points too high',b=(x.gap>10).sum(),n=len(x)),dict(what=f'{s}, {nm} schools: more than 10 points too low',b=(x.gap<-10).sum(),n=len(x))]
        L=[np.corrcoef(x[x.cl!=q].off,x[x.cl!=q].re)[0,1] for q in x.cl.unique()]; O.append(dict(what=f'{s}, {nm} schools: correlation, leaving out one cluster at a time',lo=min(L),hi=max(L)))
        sd=g[(g.paper==k)].groupby('an_schcd')['gap_'+s].agg(['var','count']); sd=sd.loc[x.index]; O.append(dict(what=f'{s}, {nm} schools: spread of the school gap; spread that pupils alone would give',b=x.gap.std(),se=np.sqrt((sd['var']/sd['count']).mean())))
o=pd.DataFrame(O).round(4); o=few(o,o.what.str.contains('more than 10 points')&(o.b<5),['b']); o.to_csv('../04_outputs/added_later2.csv',index=False); print(o.to_string())
