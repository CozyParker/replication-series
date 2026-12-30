"""Data and least squares. One row per man; the outcome is 1 if a test was seen at a clinic with the voucher code."""
import os, warnings, numpy as np, pandas as pd; warnings.filterwarnings('ignore',category=pd.errors.PerformanceWarning)
from scipy import stats
SRC=os.environ['R23_SOURCE']; OUT='../04_outputs/'
d=pd.read_csv(f'{SRC}/analysis_data.csv',encoding='utf-8-sig')
for c in ('h_test_date','date_interview'): d[c]=pd.to_datetime(d[c],format='%d-%b-%y')
C3='age read married testwillingness_score evertested timestested dummy_hivpostpone lifegainarv owninfection100 cd_finaldecision'.split(); K=C3+['dummyout_timestested']
C4='ethnic_nyanja ethnic_lomwe ethnic_yao ethnic_chewa ethnic_ngoni schooling alivechildren religion_muslim religion_other assets_score chibwenzi_all sexpast7days totalpartners12 livefortoday occupation_security occupation_skilled occupation_transport occupation_manual occupation_nojob ihs_expenditures_all ihs_wages wage0 knowledge_score wifeposhusbneg'.split()
USER=[f'username_{i}' for i in range(1,10)]; DAY=[f'endday_{i}' for i in range(1,30) if i!=9]; CLIN=[f'clinicpreference_{i}' for i in range(1,12) if i!=5]; FE=USER+DAY+CLIN
G=['Aonly','HConly','A_HC']; X2=K+FE
d['arm']=d.Aonly+2*d.HConly+3*d.A_HC; NAMES={0:'no offer',1:'appointment',2:'stake',3:'both'}
z=lambda v:(v-v.mean())/v.std()
d['Z']=z(np.log1p(d.timestested))
d['enum']=d[USER].values@np.arange(1,10); d['clinic']=d[[f'clinicpreference_{i}' for i in range(1,12)]].values@np.arange(1,12)
def prep(A):
    """Drops columns that repeat others (in order), as Stata does."""
    q=[]; keep=[]
    for j in range(A.shape[1]):
        v=A[:,j].astype(float); w=v.copy()
        for _ in range(2):
            for u in q: w=w-u*(u@w)
        if np.linalg.norm(w)>1e-8*max(np.linalg.norm(v),1e-300): q.append(w/np.linalg.norm(w)); keep.append(j)
    return keep
def fit(s,y,X,se='HC1',cl=None,const=True):
    X=list(X); s=s.dropna(subset=[y]); A=s[X].values.astype(float)
    if const: A=np.column_stack([np.ones(len(s)),A]); X=['const']+X
    k0=prep(A); A=A[:,k0]; X=[X[i] for i in k0]; v=s[y].values.astype(float); n,k=A.shape
    B=np.linalg.inv(A.T@A); b=B@(A.T@v); e=v-A@b
    if se=='HC3': u=A*(e/(1-np.einsum('ij,jk,ik->i',A,B,A)))[:,None]; S=u.T@u; df=n-k
    elif se=='cluster':
        u=pd.DataFrame(A*e[:,None]).groupby(s[cl].values).sum().values; g=len(u); S=u.T@u*g/(g-1)*(n-1)/(n-k); df=g-1
    else: u=A*e[:,None]; S=u.T@u*(n/(n-k) if se=='HC1' else 1); df=n-k
    V=B@S@B; s_=np.sqrt(np.diag(V)); q=stats.t.ppf(.975,df)
    T=pd.DataFrame(dict(b=b,se=s_,t=b/s_,p=2*stats.t.sf(abs(b/s_),df),lo=b-q*s_,hi=b+q*s_),index=X)
    tss=((v-v.mean())**2).sum() if const else (v**2).sum(); r2=1-e@e/tss
    return dict(t=T,n=n,k=k,df=df,V=pd.DataFrame(V,X,X),r2=r2,ar2=1-(1-r2)*(n-(1 if const else 0))/(n-k))
def lc(f,w):
    """Linear combination: estimate, error, p, interval."""
    w=pd.Series(w); b=(f['t'].b[w.index]*w).sum(); s=np.sqrt(w@f['V'].loc[w.index,w.index]@w); q=stats.t.ppf(.975,f['df']); return dict(b=b,se=s,p=2*stats.t.sf(abs(b/s),f['df']),lo=b-q*s,hi=b+q*s)
def resid(M,X):
    A=np.column_stack([np.ones(len(X)),X]); A=A[:,prep(A)]; Q,_=np.linalg.qr(A); return M-Q@(Q.T@M)
