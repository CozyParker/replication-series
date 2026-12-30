"""ADDED AFTER THE AUDIT (A2, A3, A6, B1, B3, B4)."""
import runpy, io, contextlib
with contextlib.redirect_stdout(io.StringIO()): F=runpy.run_path('03_flag.py'); T=runpy.run_path('04_theory.py')
from data import *; from ols import *
import warnings; warnings.filterwarnings('ignore')
a=pupils(); O=[]; put=lambda **k: O.append(k)
s=raw('retest_sample',['an_schcd','Sample']); drawn=set(s[s.Sample==1].an_schcd.astype(float)); g=a[a.matched]; odd=~g.an_schcd.isin(drawn)
put(what='matched pupils whose official school was not drawn',b=int(odd.sum())); h=g[~odd]
for x in SUB:
    f=fit(h,'gap_'+x,'paper','clusterid'); m=f['t'].loc['paper']; put(what=f'{x}: main result without them',b=m.b,se=m.se,lo=m.lo,hi=m.hi,n=f['n'],groups=f['G'])
d=h.dropna(subset=['gap_math']); put(what='schools and groups without them',b=d.an_schcd.nunique(),groups=d.clusterid.nunique(),n=int(d[d.paper==1].clusterid.nunique()),n2=int(d[d.paper==0].clusterid.nunique()))
# P2
r=raw('ap_retest_pooled',['StudentID','an_schcd','Class','Tablet_a']); r=r[r.Class==4]; r['no']=pd.to_numeric(r.StudentID,errors='coerce').isna(); q=r.groupby('an_schcd').agg(no=('no','mean'),t=('Tablet_a','first'),n=('no','size'))
for k,nm in ((0,'paper'),(1,'tablet')): z=q[q.t==k]; put(what=f'{nm} schools: retest rows without a number, in schools with none at all',b=z[z.no==1].n.sum(),n=int((z.no==1).sum()),n2=int(z.n.sum()))
for f,c in (('ap_paper_pooled',None),('ap_tablet_pooled',None)): put(what=f'{f}: rows',b=len(raw(f,['StudentID'])))
# likeness of schools of one group: error, retest, official score
rng=np.random.default_rng(20); 
for x in SUB:
    for v,c in (('error','gap_'+x),('retest',f'retest_{x}_per_common'),('official',x+'_per_common')):
        for k,nm in ((1,'paper'),(0,'tablet')):
            e=g[(g.paper==k)].dropna(subset=['gap_'+x]).groupby('an_schcd').agg(y=(c,'mean'),n=('paper','size'),cl=('clusterid','first')); e=e[e.n>=5]; e=e[e.groupby('cl').y.transform('size')>1]
            cl=pd.factorize(e.cl)[0]; K=np.bincount(cl); n0=(len(e)-(K**2).sum()/len(e))/(len(K)-1)
            def icc(y): m=np.bincount(cl,y)/K; b=(K*(m-y.mean())**2).sum()/(len(K)-1); w=((y-m[cl])**2).sum()/(len(y)-len(K)); return (b-w)/(b+(n0-1)*w)
            y=e.y.values; ob=icc(y); D=np.array([icc(rng.permutation(y)) for _ in range(9999)]); put(what=f'{x}, {nm} schools: likeness of the {v} within groups',b=ob,p=(1+(D>=ob).sum())/10000,n=len(e),groups=len(K))
# P12: one start at a time
C=classes(); E=F['comps']; km=F['km']; F['rng']
for x,e in zip(SUB,['math','telugu','eng']):
    P=E(C,e); H=C.loc[P.index,f'csf_{e}_index_homogeneity'].values; t=C.loc[P.index,'tabletdata'].values==0; S=[]
    for _ in range(100): l=km(P.values,6,1); j=min(range(6),key=lambda q:H[l==q].mean() if (l==q).any() else 9); S.append(100*(l==j)[t].mean())
    put(what=f'{x}: six groups, 100 single starts, paper classes flagged, percent',b=np.median(S),lo=min(S),hi=max(S))
ob,D,n,k=T['shuffle'](T['prep'](T['P'],'flag'),'stratum'); put(what='T1: one-sided share doubled',b=ob,p=2*(1+(D>=ob).sum())/(1+len(D)))
o=pd.DataFrame(O).round(4); o=few(o,o.what.str.contains('none at all')&(o.n<5),['n']); o.to_csv('../04_outputs/after_audit.csv',index=False); print(o.to_string())
