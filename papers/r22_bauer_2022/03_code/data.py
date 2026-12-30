"""Data and least squares. Changes in uncertainty and yields are in percentage points, shares and dollar in percent."""
import os, numpy as np, pandas as pd
from scipy import stats
SRC=os.environ['R22_SOURCE']; OUT='../04_outputs/'
rd=lambda f,c: pd.read_csv(f'{SRC}/{f}',na_values=['n/a','NaN']).rename(columns={c:'t'}).assign(t=lambda d:pd.to_datetime(d.t.astype(str).str.strip(),format='mixed')).set_index('t')
Y={'y5':'5-year yield','y10':'10-year yield','tips':'10-year yield, inflation-protected','sp':'S&P 500','vix':'VIX','usd':'dollar index'}
def units(d,ren): d=d.rename(columns=ren); d['sp']*=100; d['usd']*=-100; return d
M=units(rd('tab4data.csv','Time'),dict(dSVENY05='y5',dSVENY10='y10',dTIPSY10='tips',sp_daily='sp',dvix='vix',dollar_ret_pm='usd',mpu_level_lag='lag'))
M['inter']=M.mps*M.lag
D=units(rd('tabf1_data.csv','Time'),dict(monshk_daily='mps',dSVENY05='y5',dSVENY10='y10',sp_daily='sp',dvix='vix',dollar_ret_pm='usd'))
F=rd('fomc_dates.csv','Date'); U=rd('mpu.csv','date'); U['mpu']=U.mpu10.diff()
def fit(d,y,X,se='HC0',lags=4):
    """Least squares with White (HC0), HC1, HC3 or Newey-West errors."""
    X=[X] if isinstance(X,str) else list(X); s=d[[y]+X].dropna(); A=np.column_stack([np.ones(len(s)),s[X]]); v=s[y].values; n,k=A.shape
    B=np.linalg.inv(A.T@A); b=B@(A.T@v); e=v-A@b
    if se=='HC3': u=A*(e/(1-np.einsum('ij,jk,ik->i',A,B,A)))[:,None]; S=u.T@u
    else:
        u=A*e[:,None]; S=u.T@u*(n/(n-k) if se=='HC1' else 1)
        if se=='NW':
            for l in range(1,lags+1): g=u[l:].T@u[:-l]; S=S+(1-l/(lags+1))*(g+g.T)
    V=B@S@B; s_=np.sqrt(np.diag(V)); q=stats.t.ppf(.975,n-k)
    T=pd.DataFrame(dict(b=b,se=s_,t=b/s_,p=2*stats.t.sf(abs(b/s_),n-k),lo=b-q*s_,hi=b+q*s_),index=['const']+X)
    return dict(t=T,n=n,r2=1-e@e/((v-v.mean())**2).sum(),V=V,k=k,df=n-k)
