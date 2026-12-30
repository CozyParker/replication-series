"""Data and survey regressions. One row per girl; the lot was by school, inside three districts."""
import os, re, warnings, numpy as np, pandas as pd; warnings.filterwarnings('ignore')
from scipy import stats
SRC=os.environ['R24_SOURCE']; OUT='../04_outputs/'
d=pd.read_stata(f'{SRC}/WBR_Zambia.dta',convert_categoricals=False).copy()
DEM='base_age base_grade base_repeated base_parents_alive_n base_hh_size base_bio_brothers_hh base_bio_sisters_hh base_days_meat base_days_2meals base_days_not_enough base_ses'.split()
d['Pay']=np.where(d.treatgroup.isna(),0,d.treatgroup==2).astype(float); d['Nopay']=np.where(d.treatgroup.isna(),0,d.treatgroup==1).astype(float); d['w']=d.w_sampling_e; d['one']=1.0
SCH,DIS='base_emis_code','district_code'
full=d; d=d.dropna(subset=[SCH,DIS,'w']).copy()   # as Stata's survey commands do
whole=lambda s:s.where(s%1==0)
d['T']=(whole(d.base_teased_happened)>0).astype(float).where(whole(d.base_teased_happened).notna()); d['BT']=d.treatment*d['T']
def keepcols(A):
    q=[]; k=[]
    for j in range(A.shape[1]):
        v=A[:,j].astype(float); w=v.copy()
        for _ in range(2):
            for u in q: w=w-u*(u@w)
        if np.linalg.norm(w)>1e-7*max(np.linalg.norm(v),1e-300): q.append(w/np.linalg.norm(w)); k.append(j)
    return k
def meat(U,s,strata=True):
    """Spread of the school totals inside districts (Taylor formula for surveys)."""
    U=pd.DataFrame(U); U['p']=s[SCH].values; U['h']=s[DIS].values if strata else 0; Z=U.groupby(['h','p']).sum(); M=0; df=len(Z)
    for h,z in Z.groupby(level=0): z=z.values; n=len(z); z=z-z.mean(0); M=M+n/(n-1)*z.T@z; df-=1
    return M,df
def table(b,V,df,X):
    s=np.sqrt(np.diag(V)); q=stats.t.ppf(.975,df); return pd.DataFrame(dict(b=b,se=s,p=2*stats.t.sf(abs(b/s),df),lo=b-q*s,hi=b+q*s),index=X)
def fit(s,y,X,w='w',strata=True,fe=None):
    """Weighted least squares with survey errors. fe: a column turned into marks."""
    X=list(X); s=s.dropna(subset=[y]+X+([fe] if fe else [])); A=np.column_stack([np.ones(len(s)),s[X].values.astype(float)]); N=['const']+X
    if fe: D=pd.get_dummies(s[fe],drop_first=True).astype(float); A=np.column_stack([A,D.values]); N+=[f'{fe}_{c}' for c in D]
    v=s[y].values.astype(float); W=s[w].values.astype(float); k=keepcols(A*np.sqrt(W)[:,None]); A=A[:,k]; N=[N[i] for i in k]
    B=np.linalg.inv((A*W[:,None]).T@A); b=B@(A.T@(W*v)); e=v-A@b; M,df=meat(A*(W*e)[:,None],s,strata); V=B@M@B; m=np.average(v,weights=W)
    return dict(t=table(b,V,df,N),V=pd.DataFrame(V,N,N),n=len(s),df=df,r2=1-(W*e*e).sum()/(W*(v-m)**2).sum(),s=s,X=N)
def lc(f,w):
    w=pd.Series(w,dtype=float); b=(f['t'].b[w.index]*w).sum(); s=np.sqrt(w@f['V'].loc[w.index,w.index]@w); q=stats.t.ppf(.975,f['df']); return dict(b=b,se=s,p=2*stats.t.sf(abs(b/s),f['df']),lo=b-q*s,hi=b+q*s)
def glm(s,y,X,kind,w='w'):
    """Logit, ordered logit or Poisson, weighted, with survey errors. Newton steps on the weighted likelihood."""
    X=list(X); s=s.dropna(subset=[y]+X); W=s[w].values.astype(float); v=s[y].values.astype(float); x=s[X].values.astype(float); m,sd=x.mean(0),x.std(0); 
    if kind=='ologit': L=np.sort(np.unique(v[W>0])); J=len(L)-1; c=np.searchsorted(L,v); A=x-m
    else: A=np.column_stack([np.ones(len(s)),x-m])
    F=lambda z:1/(1+np.exp(-z))
    def score(b):
        if kind=='logit': return A*(v-F(A@b))[:,None]
        if kind=='poisson': return A*(v-np.exp(A@b))[:,None]
        cut=np.concatenate([[-np.inf],b[:J],[np.inf]]); g=A@b[J:]; hi,lo=F(cut[c+1]-g),F(cut[c]-g); fh,fl=hi*(1-hi),lo*(1-lo); P=np.maximum(hi-lo,1e-300); S=np.zeros((len(v),J+A.shape[1]))
        for j in range(J): S[:,j]=((c==j)*fh-(c==j+1)*fl)/P
        S[:,J:]=-A*((fh-fl)/P)[:,None]; return S
    if kind=='ologit': q=np.cumsum([W[c==j].sum() for j in range(J+1)])[:J]/W.sum(); b=np.concatenate([np.log(q/(1-q)),np.zeros(A.shape[1])])
    else: p=np.average(v,weights=W); b=np.zeros(A.shape[1]); b[0]=np.log(p/(1-p)) if kind=='logit' else np.log(p)
    def hess(b):
        if kind=='ologit':
            H=np.zeros((len(b),)*2)
            for j in range(len(b)): h=np.zeros(len(b)); h[j]=1e-5; H[:,j]=-(W@score(b+h)-W@score(b-h))/2e-5
            return (H+H.T)/2
        p=F(A@b)*(1-F(A@b)) if kind=='logit' else np.exp(A@b); return (A*(W*p)[:,None]).T@A
    for _ in range(100):
        st=np.linalg.solve(hess(b),W@score(b)); b=b+st
        if abs(st).max()<1e-10: break
    B=np.linalg.inv(hess(b)); M,df=meat(score(b)*W[:,None],s); V=B@M@B; N=([f'cut{j}' for j in range(J)] if kind=='ologit' else ['const'])+X
    return dict(t=table(b,V,df,N),V=pd.DataFrame(V,N,N),n=len(s),df=df,A=A,W=W,b=b,V0=V,m=m,s=s,X=N)
def dydx(f,v):
    """Average change in the chance when a mark goes from 0 to 1 (logit), delta method."""
    j=f['X'].index(v); F=lambda z:1/(1+np.exp(-z)); A1,A0=f['A'].copy(),f['A'].copy(); A1[:,j]=1-f['m'][j-1]; A0[:,j]=-f['m'][j-1]; w=f['W']/f['W'].sum(); p1,p0=F(A1@f['b']),F(A0@f['b']); g=(A1*(w*p1*(1-p1))[:,None]).sum(0)-(A0*(w*p0*(1-p0))[:,None]).sum(0); b=w@(p1-p0); s=np.sqrt(g@f['V0']@g); q=stats.t.ppf(.975,f['df']); return dict(b=b,se=s,p=2*stats.t.sf(abs(b/s),f['df']),lo=b-q*s,hi=b+q*s)
