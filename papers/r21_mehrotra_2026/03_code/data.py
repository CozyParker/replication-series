"""Data and least squares. Nothing on single people is printed or saved."""
import os, numpy as np, pandas as pd
from scipy import stats
SRC=os.environ['R21_SOURCE']; OUT='../04_outputs/'
rd=lambda f: pd.read_stata(f'{SRC}/{f}.dta',convert_categoricals=False).select_dtypes('number').astype(float)
S=rd('lab_data_senders-final'); L=rd('lab_paneldata_senders'); R=rd('lab_data_receivers-final')
COV='gambles_rejected player1_gender household_head sc st fc age married literate agri_wage agri_self nonagri_wage nonagri_self salaried land_acre survey_trust att_disc_3b'.split()
S=S.copy(); S['f1']=S.r1_gender2; S['f2']=S.r2_gender2
def fit(d,y,X,cov=(),fe=('village_ID','enumerator_ID'),cl=None,nested=0):
    """HC1 as Stata's robust, or clustered. Fixed effects as dummies; columns that add nothing are dropped.
    nested = number of dummies that lie inside the clusters; they do not count as parameters (as in Stata's areg and xtreg)."""
    X=[X] if isinstance(X,str) else list(X); u=list(dict.fromkeys(X+list(cov))); s=d[list(dict.fromkeys([y]+u+list(fe)+([cl] if cl else [])))].dropna()
    M=[np.ones(len(s))]+[s[c].values for c in u]
    for f in fe: v=np.unique(s[f]); M+=[(s[f].values==k)*1. for k in v[1:]]
    A=[]; 
    for c in M:
        if not A: A=[c]; continue
        Q=np.column_stack(A); r=c-Q@np.linalg.lstsq(Q,c,rcond=None)[0]
        if (r@r)>1e-9*max(c@c,1): A.append(c)
        else: A.append(None); A=[a for a in A if a is not None]
    M=np.column_stack(A); Y=s[y].values; B=np.linalg.inv(M.T@M); b=B@(M.T@Y); e=Y-M@b; n,k=M.shape
    if cl: g=pd.factorize(s[cl])[0]; G=g.max()+1; U=np.zeros((G,k)); np.add.at(U,g,M*e[:,None]); V=B@(U.T@U)@B*G/(G-1)*(n-1)/(n-k+nested); df=G-1
    else: V=B@((M*e[:,None]**2).T@M)@B*n/(n-k); df=n-k
    se=np.sqrt(np.diag(V))[1:1+len(X)]; b1=b[1:1+len(X)]; q=stats.t.ppf(.975,df)
    T=pd.DataFrame(dict(b=b1,se=se,p=2*stats.t.sf(abs(b1/se),df),lo=b1-q*se,hi=b1+q*se),index=X)
    return dict(t=T,n=n,r2=1-e@e/((Y-Y.mean())**2).sum(),mean=Y.mean(),V=V,df=df)
