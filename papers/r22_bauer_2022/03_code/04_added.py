"""Looks added after the lock. Labelled as such in the write-up."""
from data import *
T=pd.Timestamp; X=['mps','mpu']; R=[]; d0=T('2011-08-09')
def a(k,w,f,v='mpu'): r=f['t'].loc[v]; R.append(dict(look=k,what=w,coef=r.b,se=r.se,p=r.p,lo=r.lo,hi=r.hi,n=f['n']))
i=D.index.get_loc(d0); print(D.iloc[i-3:i+3][['mpu','y10','sp','vix']]); print('S&P rank of the day among the 197:',int(M.sp.rank(ascending=False)[d0]))
W=M.drop(d0)
for y in Y: a('A1',f'{Y[y]}: without 9 August 2011',fit(W,y,X))
a('A1','S&P 500, third column: without 9 August 2011',fit(W,'sp',X+['lag','inter']))
a('A1','S&P 500, after June 2009: without 9 August 2011',fit(W[W.index>'2009-06-30'],'sp',X))
s3=rd('mps_incl_unsched_and_crisis.csv','Time').monshk_daily; q=D.drop(columns='mps').join(s3.rename('mps'),how='inner').drop(d0)
for y in ('y10','sp','vix'): a('A2',f'{Y[y]}: all 228 announcements but 9 August 2011',fit(q,y,X))
L=pd.Series({k:abs(fit(M.drop(k),'sp',X)['t'].b.mpu-fit(M,'sp',X)['t'].b.mpu) for k in M.index}).sort_values(ascending=False); print('three meetings that move the S&P number most:',L.head(3).round(2).to_dict())
R=pd.DataFrame(R); R.round(5).to_csv(OUT+'added.csv',index=False); print(R.round(3).to_string())
O=D[~D.index.isin(F.index)&D.mpu.notna()]; N=O[(O.index<'2007-07-01')|(O.index>'2009-06-30')]; R=[R]
for y in ('y10','sp','vix'): f=fit(N,y,['mpu']); r=f['t'].loc['mpu']; R.append(pd.DataFrame([dict(look='A3',what=f'{Y[y]}: ordinary days without July 2007 to June 2009, no surprise',coef=r.b,se=r.se,p=r.p,lo=r.lo,hi=r.hi,n=f['n'])]))
R=pd.concat(R); R.round(5).to_csv(OUT+'added.csv',index=False); print(R.tail(3).round(3).to_string())
