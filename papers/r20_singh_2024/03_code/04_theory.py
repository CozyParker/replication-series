"""Locked theory test. Likeness = mean product over pairs of schools of one cluster / variance, after taking out stratum means."""
from data import *
import warnings; warnings.filterwarnings('ignore')
rng=np.random.default_rng(20261230); c=classes(); i=info().set_index('an_schcd'); B=9999; O=[]
c['mandal']=c.an_schcd.map(i.MandalName); c['moved']=c.an_schcd.map(i.Tablet)!=c.an_schcd.map(i.Tablet_a)
F=[s+'_cluster4' for s in SUB]; c['flag']=(c[F].fillna(0).max(axis=1)).where(c[F].notna().any(axis=1)); H=[f'csf_{e}_index_homogeneity' for e in ['math','telugu','eng']]; c['same']=c[H].mean(axis=1)
c['score']=c[[f'csf_{e}_class_meanscore' for e in ['math','telugu','eng']]].mean(axis=1); c['third']=np.digitize(c.pupils,c.pupils.quantile([1/3,2/3]).values,right=True)
c=c[c.clusterid.notna()&c.private.notna()].copy(); c['stratum']=c.private.astype(int).astype(str)+'_'+c.third.astype(str)
def prep(d,v):
    d=d[d[v].notna()].copy(); d['r']=d[v]-d.groupby('stratum')[v].transform('mean'); d=d[d.groupby('clusterid').r.transform('size')>1]; return d
def like(r,cl,n):
    s=np.bincount(cl,r,n); q=np.bincount(cl,r*r,n); k=np.bincount(cl,minlength=n); return ((s*s-q).sum()/(k*(k-1)).sum())/(r*r).mean()
def shuffle(d,by):
    cl=pd.factorize(d.clusterid)[0]; n=cl.max()+1; r=d.r.values; g=pd.factorize(d[by] if isinstance(by,str) else d[by].astype(str).agg('|'.join,axis=1))[0]; ob=like(r,cl,n); base=np.argsort(g,kind='stable'); D=np.empty(B)
    for b in range(B):
        o=np.argsort(g+rng.random(len(g))); x=np.empty(len(r)); x[base]=r[o]; D[b]=like(x,cl,n)
    return ob,D,len(d),n
def add(t,what,ob,D,n,k): 
    D0=D-D.mean(); O.append(dict(test=t,what=what,likeness=ob,p=(1+(abs(D0)>=abs(ob-D.mean())).sum())/(1+B),chance=D.mean(),lo=np.quantile(D,.025),hi=np.quantile(D,.975),mde=2.8*D.std(),schools=n,clusters=k))
P=c[c.tabletdata==0]; T=c[c.tabletdata==1]
add('T1','flag, paper schools',*shuffle(prep(P,'flag'),'stratum')); print(O[-1])
add('T3','flag, paper, shuffles within block and kind of school',*shuffle(prep(P,'flag'),['mandal','private']))
for s in SUB: add('T4',f'flag {s}, paper',*shuffle(prep(P,s+'_cluster4'),'stratum'))
add('T4','sameness, paper',*shuffle(prep(P,'same'),'stratum')); add('T4','sameness, tablet',*shuffle(prep(T,'same'),'stratum'))
add('T5','flag, tablet',*shuffle(prep(T,'flag'),'stratum')); add('T5','score, paper',*shuffle(prep(P,'score'),'stratum')); add('T5','score, tablet',*shuffle(prep(T,'score'),'stratum'))
add('T6','flag, paper, without moved schools',*shuffle(prep(P[~P.moved],'flag'),'stratum'))
add('T7','flag, paper, government pairs',*shuffle(prep(P[P.private==0],'flag'),'stratum')); add('T7','flag, paper, private pairs',*shuffle(prep(P[P.private==1],'flag'),'stratum'))
def boot(v,t,what):
    p,q=prep(P,v),prep(T,v); f=lambda d:like(d.r.values,pd.factorize(d.clusterid)[0],d.clusterid.nunique()); ob=f(p)-f(q); D=np.empty(B)
    def pack(d): 
        g=d.groupby('clusterid').r; s=g.sum().values; qq=(d.r**2).groupby(d.clusterid).sum().values; k=g.size().values; return s*s-qq,k*(k-1),qq,k
    a,b=pack(p),pack(q)
    def one(z): w=rng.integers(len(z[0]),size=len(z[0])); return z[0][w].sum()/z[1][w].sum()/(z[2][w].sum()/z[3][w].sum())
    for i in range(B): D[i]=one(a)-one(b)
    O.append(dict(test=t,what=what,likeness=ob,lo=np.quantile(D,.025),hi=np.quantile(D,.975),p=2*min((D<=0).mean(),(D>=0).mean()),schools=len(p)+len(q)))
boot('same','T2','sameness: paper minus tablet'); boot('score','T5','score: paper minus tablet'); boot('flag','T5','flag: paper minus tablet')
# T7 mixed pairs, T8, T9
d=prep(P,'flag'); g=d[d.private==0].groupby('clusterid').r.agg(['sum','size']); h=d[d.private==1].groupby('clusterid').r.agg(['sum','size']); j=g.join(h,lsuffix='g',rsuffix='p',how='inner'); O.append(dict(test='T7',what='flag, paper, government with private',likeness=(j['sumg']*j['sump']).sum()/(j['sizeg']*j['sizep']).sum()/(d.r**2).mean(),clusters=len(j)))
Z=P[F].dropna(); Z=Z-Z.mean(); O.append(dict(test='T8',what='flags of the three subjects within a school',likeness=np.mean([np.corrcoef(Z[a],Z[b])[0,1] for a,b in ((F[0],F[1]),(F[0],F[2]),(F[1],F[2]))]),schools=len(Z)))
d=prep(P,'flag'); cl=pd.factorize(d.clusterid)[0]; k=np.bincount(cl); f=d.flag.values; g=pd.factorize(d.stratum)[0]; base=np.argsort(g,kind='stable'); obs=np.bincount(cl,f); D=[]
for _ in range(B): o=np.argsort(g+rng.random(len(g))); x=np.empty(len(f)); x[base]=f[o]; s=np.bincount(cl,x); D.append(((s==k).sum(),(s==0).sum()))
D=np.array(D); 
for q,nm,ob in ((0,'clusters with every paper school flagged',(obs==k).sum()),(1,'clusters with no paper school flagged',(obs==0).sum())): O.append(dict(test='T9',what=nm,likeness=ob,chance=D[:,q].mean(),lo=np.quantile(D[:,q],.025),hi=np.quantile(D[:,q],.975),clusters=len(k)))
o=pd.DataFrame(O).round(4); o.to_csv('../04_outputs/theory.csv',index=False); print(o.to_string()); print('flag rate paper, tablet',P.flag.mean(),T.flag.mean(),'schools per cluster',prep(P,'flag').groupby('clusterid').size().describe().round(1).to_dict())
