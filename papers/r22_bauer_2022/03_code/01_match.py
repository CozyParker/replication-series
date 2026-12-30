"""P1 and P2: Tables 2, 3, 4 (accepted manuscript) and D.1 (working paper); inputs rebuilt.
The accepted manuscript was read after the first run. It differs from the working paper only in the dollar columns of Table 4, where 13 of our 15 numbers did not match the working paper."""
from data import *
R=[]
def c(tab,row,col,pr,ours):
    x=str(pr); dg=len(x.split('.')[1]) if '.' in x else 0; u=10.**-dg; d=abs(round(ours,dg)-float(x)); R.append(dict(table=tab,row=row,column=col,printed=pr,ours=round(float(ours),5),match=bool(d<u/2),within_one_unit=bool(d<1.5*u)))
# Table 4: printed values, as text to keep the digits
P={'y5':dict(m=['0.65','0.53','1.26'],mt=['8.64','6.33','6.51'],u=['0.60','0.81'],ut=['2.76','3.49'],i='-0.66',it='-3.54',r=['0.46','0.51','0.57']),
'y10':dict(m=['0.46','0.32','0.74'],mt=['7.42','4.78','4.42'],u=['0.68','0.86'],ut=['2.82','3.33'],i='-0.38',it='-2.33',r=['0.27','0.34','0.38']),
'tips':dict(m=['0.44','0.33','1.25'],mt=['6.06','4.35','3.57'],u=['0.72','0.88'],ut=['3.13','3.62'],i='-0.97',it='-2.68',r=['0.20','0.26','0.36']),
'sp':dict(m=['-3.31','-1.60','-11.22'],mt=['-3.32','-1.26','-3.13'],u=['-8.66','-10.88'],ut=['-1.75','-2.16'],i='8.73',it='2.82',r=['0.05','0.09','0.13']),
'vix':dict(m=['4.07','-0.28','16.95'],mt=['2.83','-0.12','2.99'],u=['22.06','26.60'],ut=['1.73','1.95'],i='-15.63',it='-2.75',r=['0.04','0.14','0.21']),
'usd':dict(m=['2.51','1.79','12.30'],mt=['3.83','2.56','4.39'],u=['3.66','6.01'],ut=['1.94','4.01'],i='-9.53',it='-4.42',r=['0.11','0.14','0.32'])}
for y,p in P.items():
    f=[fit(M,y,X) for X in (['mps'],['mps','mpu'],['mps','mpu','lag','inter'])]
    for k in range(3): c('4',Y[y],f'surprise ({k+1})',p['m'][k],f[k]['t'].b.mps); c('4',Y[y],f'surprise t ({k+1})',p['mt'][k],f[k]['t'].t.mps); c('4',Y[y],f'R2 ({k+1})',p['r'][k],f[k]['r2'])
    for k in (1,2): c('4',Y[y],f'uncertainty ({k+1})',p['u'][k-1],f[k]['t'].b.mpu); c('4',Y[y],f'uncertainty t ({k+1})',p['ut'][k-1],f[k]['t'].t.mpu)
    c('4',Y[y],'product (3)',p['i'],f[2]['t'].b.inter); c('4',Y[y],'product t (3)',p['it'],f[2]['t'].t.inter)
# meetings rebuilt from the dates file (P2)
T=pd.Timestamp; cr=lambda i:(i>=T('2007-07-01'))&(i<=T('2009-06-30'))
G=F.join(U,how='left'); G=G[(G.index>='1994-01-01')&(G.index<='2020-09-30')&G.MP1.notna()]
B=G[~cr(G.index)&(G.index!=T('2001-09-17'))&(G.Unscheduled==0)]
# the authors' code leaves out the last day of its range (MATLAB's default), found by the audit
u=U[(U.index>='1994-01-01')&(U.index<'2020-09-30')]; N=u[~cr(u.index)&~u.index.isin(G.index)]
A=rd('fomc_actions_clean.csv','Date'); w=B[(B.index>='2012-01-01')&(B.index<='2018-12-31')].join(A.SEP)
def ss(x): x=x.dropna(); m=x.mean(); return dict(n=len(x),mean=m,t=m/np.sqrt(((x-m)**2).sum()/len(x)**2),sd=x.std(),skew=stats.skew(x),cum=x.sum())
for nm,x,p in (('meetings',B.mpu,('197','-0.016','-8.94','0.025','-1.64','-3.16')),('other days',N.mpu,('6032','0.000','1.37','0.019','1.31','2.08')),('2012 to 2018, all',w.mpu,('56','-0.008','-4.60','0.013','-0.56','-0.44')),('2012 to 2018, with projections',w.mpu[w.SEP==1],('29','-0.013','-5.12','0.014','-0.33','-0.38')),('2012 to 2018, without projections',w.mpu[w.SEP==0],('27','-0.002','-1.35','0.009','0.68','-0.06'))):
    for (k,v),q in zip(ss(x).items(),p): c('2',nm,k,q,v)
S3=rd('mps_incl_unsched_and_crisis.csv','Time').monshk_daily
T3=[('2011-08-09','-0.137','-0.032'),('2008-12-16','-0.134','-0.252'),('1995-07-06','-0.129','-0.213'),('1998-11-17','-0.123','-0.032'),('1994-05-17','-0.101','-0.140'),('2008-11-25','-0.096','-0.156'),('1998-10-15','-0.083','0.085'),('2009-03-18','-0.081','-0.189'),('2004-06-30','-0.074','-0.091'),('2008-10-29','-0.074','-0.108'),('2008-10-08','0.116','-0.020'),('2004-01-28','0.052','0.115'),('1994-04-18','0.038','0.207'),('1994-02-04','0.032','0.139'),('1995-03-28','0.028','0.121')]
g=G.mpu.sort_values(); assert set(g.index[:10])|set(g.index[-5:])==set(T(a) for a,_,_ in T3),'Table 3 days differ'
for a,p,q in T3: c('3',a,'uncertainty',p,G.mpu[T(a)]); c('3',a,'surprise',q,S3[T(a)])
dr=rd('2019-09-24 FOMC Drift FOMC Dates.csv','Time'); dr=dr[dr.index.notna()]; dr.columns=['d1','d2','d3','d']; H=G[G.Unscheduled==0].join(dr.d*100)
for nm,x,p in (('1994 to 2017',H[(H.index<='2017-12-31')&~cr(H.index)&(H.index!=T('2001-09-17'))],('-0.004','-1.61','-0.016','-7.37','0.010','176')),('1994 to March 2011',H[(H.index>='1994-02-01')&(H.index<='2011-03-31')],('-0.006','-3.66','-0.020','-7.93','0.058','138'))):
    f=fit(x,'mpu','d'); t=f['t']
    for k,q,v in zip(('drift','drift t','constant','constant t','R2','n'),p,(t.b.d,t.t.d,t.b.const,t.t.const,f['r2'],f['n'])): c('D.1',nm,k,q,v)
R=pd.DataFrame(R); R.to_csv(OUT+'match.csv',index=False); print(R.groupby('table')[['match','within_one_unit']].agg(['sum','count'])); print(R[~R.match].to_string())
# P2
print('same meetings:',B.index.equals(M.index),'| largest gap uncertainty',abs(B.mpu-M.mpu).max(),'| level',abs(U.mpu10.shift().reindex(M.index)-M.lag).max())
v=pd.concat([rd('vixarchive.csv','Date')['VIX Close'],rd('vixcurrent_oct2020.csv','Date')['VIX Close']]); v=v[~v.index.duplicated()].sort_index().astype(float); q=(v.diff().reindex(M.index)-M.vix).abs(); print('VIX: days that differ by over 0.005:',(q>.005).sum(),'missing',q.isna().sum(),'largest',q.max())
print('falls among all',len(G),(G.mpu<0).sum()); f=fit(M,'y10',['mps','mpu']); print(f['t'],f['n'],f['r2'])
