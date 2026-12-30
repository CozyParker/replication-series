"""P3 to P11, as planned."""
from data import *
C=[]; X=['mps','mpu']; rng=np.random.default_rng(22); T=pd.Timestamp
def a(chk,what,f=None,v='mpu',**k):
    if f is not None: r=f['t'].loc[v]; k=dict(coef=r.b,se=r.se,t=r.t,p=r.p,lo=r.lo,hi=r.hi,n=f['n'],**k)
    C.append(dict(check=chk,what=what,**k))
Z=lambda d,y='y10',X=X,**k: fit(d,y,X,**k)
a('head','headline: 10-year yield',Z(M))
for y in Y: a('head',Y[y],Z(M,y))
for y in ('y10','y5','sp'):
    a('P3',Y[y]+', HC3',Z(M,y,se='HC3')); a('P3',Y[y]+', Newey-West, 4 meetings',Z(M,y,se='NW'))
for y in ('y10','sp'):
    L=pd.DataFrame({i:Z(M.drop(i),y)['t'].loc['mpu'] for i in M.index}).T
    for nm,i in (('lowest',L.b.idxmin()),('highest',L.b.idxmax()),('largest p',L.p.idxmax())): r=L.loc[i]; a('P4',f'{Y[y]}: one meeting left out, {nm} ({i.date()})',coef=r.b,se=r.se,p=r.p,lo=r.lo,hi=r.hi,n=196)
    o=M.mpu.sort_values().index; T3d=[T(q) for q in ('2011-08-09','1995-07-06','1998-11-17','1994-05-17','2004-06-30','2004-01-28','1994-02-04','1995-03-28')]
    a('P4',f'{Y[y]}: without the days of Table 3 that are in the sample ({len([q for q in T3d if q in M.index])})',Z(M.drop([q for q in T3d if q in M.index]),y)); a('P4',f'{Y[y]}: without the 10 largest falls and 5 largest rises in the sample',Z(M.drop([*o[:10],*o[-5:]]),y))
    q=M.assign(mpu=M.mpu.clip(*M.mpu.quantile([.05,.95]))); a('P4',f'{Y[y]}: uncertainty cut at the 5th and 95th percentile',Z(q,y))
    import statsmodels.api as sm
    r=sm.QuantReg(M[y],sm.add_constant(M[X])).fit(.5); ci=r.conf_int().loc['mpu']; a('P4',f'{Y[y]}: median regression',coef=r.params.mpu,se=r.bse.mpu,p=r.pvalues.mpu,lo=ci[0],hi=ci[1],n=197)
    # P5: uncertainty change with the surprise held, reordered (t-statistics compared)
    A=np.column_stack([np.ones(197),M.mps]); res=lambda v: v-A@np.linalg.lstsq(A,v,rcond=None)[0]; u=res(M.mpu.values); fitted=M.mpu.values-u; t0=abs(Z(M,y)['t'].t.mpu); k=0
    for _ in range(9999):
        k+= abs(Z(M.assign(mpu=fitted+rng.permutation(u)),y)['t'].t.mpu)>=t0-1e-12
    a('P5',f'{Y[y]}: 9,999 reorderings',p=(k+1)/10000)
E2=rd('tabe2_data.csv','Time'); W=M.assign(sq=M.mps**2,tf=E2.tf,pf=E2.pf)
for y in ('y10','sp'):
    for nm,x in (('square of the surprise',X+['sq']),('two surprises, today and path',['tf','pf','mpu']),('level the day before',X+['lag'])): a('P6',f'{Y[y]}: {nm}',Z(W,y,x))
    e=M[M.index<'2007-07-01']; l=M[M.index>'2009-06-30']; a('P7',f'{Y[y]}: before July 2007',Z(e,y)); a('P7',f'{Y[y]}: after June 2009',Z(l,y))
    q=M.assign(post=(M.index>'2009-06-30')*1.); q['mp']=q.mps*q.post; q['up']=q.mpu*q.post; a('P7',f'{Y[y]}: difference, late minus early',Z(q,y,X+['post','mp','up']),'up')
    z=M[~(((M.index>='2008-12-16')&(M.index<='2015-12-16'))|(M.index>='2020-03-01'))]; a('P7',f'{Y[y]}: without years with rates near zero',Z(z,y))
allF=F.index[F.index.isin(D.index)]; O=D[~D.index.isin(F.index)]; O=O[O.mpu.notna()]
print('meeting days in the daily file',int(D.fomcdum.sum()),'ordinary days',len(O))
# The package has no policy surprise for ordinary days (the column is zero there). So the comparison leaves the surprise out on both kinds of day;
# and, added after the lock, it holds the day's change in the 2-year yield equal, which stands in for news on the path of rates.
assert (O.mps==0).all(); y2=rd('tabe1_data.csv','Time').SVENY02.diff().rename('d2'); O=O.join(y2); M2=M.join(y2); print('2-year change missing',M2.d2.isna().sum(),O.d2.isna().sum(),'correlation with the surprise',M2.d2.corr(M2.mps))
for y in ('y10','y5','sp','vix','usd'):
  for lab,x in (('no surprise',['mpu']),('2-year yield held equal, added later',['mpu','d2'])):
    q=pd.concat([M2[[y]+x].assign(m=1.),O[[y]+x].assign(m=0.)]); inter=[]
    for c in x: q['m_'+c]=q.m*q[c]; inter.append('m_'+c)
    a('P8',f'{Y[y]}: meetings, {lab}',Z(M2,y,x)); a('P8',f'{Y[y]}: ordinary days, {lab}',Z(O,y,x)); a('P8',f'{Y[y]}: meetings minus ordinary days, {lab}',Z(q,y,x+['m']+inter),'m_mpu')
s3=rd('mps_incl_unsched_and_crisis.csv','Time').monshk_daily
q=D.drop(columns='mps').join(s3.rename('mps'),how='inner')
for y in ('y10','y5','sp','vix','usd'): a('P9',f'{Y[y]}: all announcements, with unscheduled and crisis',Z(q,y))
p=pd.Series({y:Z(M,y)['t'].p.mpu for y in Y}).sort_values(); h=(p*np.arange(6,0,-1)).cummax().clip(upper=1)
for y in p.index: a('P10',Y[y],p=h[y],note=f'before Holm {p[y]:.4f}')
sd=M.mpu.std(); mn=-M.mpu.mean()
for y in Y:
    r=Z(M,y)['t'].loc['mpu']; g=100 if y in('y5','y10','tips') else 1; a('P11',f'{Y[y]}: per standard deviation ({sd:.4f})',coef=r.b*sd*g,lo=r.lo*sd*g,hi=r.hi*sd*g); a('P11',f'{Y[y]}: average fall at a meeting ({mn:.4f})',coef=-r.b*mn*g,lo=-r.hi*mn*g,hi=-r.lo*mn*g); a('P11',f'{Y[y]}: R2 added',coef=Z(M,y)['r2']-Z(M,y,'mps')['r2'])
C=pd.DataFrame(C); C.round(5).to_csv(OUT+'checks.csv',index=False); pd.set_option('display.width',220); print(C.round(4).to_string())
