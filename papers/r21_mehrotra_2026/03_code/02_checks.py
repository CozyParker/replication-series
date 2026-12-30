"""Planned checks P2 to P13 of 01_identification.md."""
from data import *
import math
O=[]
def out(ck,what,m=None,x=None,**k):
    r=dict(check=ck,what=what)
    if m is not None: t=m['t'].loc[x]; r.update(coef=t.b,se=t.se,p=t.p,lo=t.lo,hi=t.hi,n=m['n'])
    r.update(k); O.append(r); print({a:(round(b,4) if isinstance(b,float) else b) for a,b in r.items()})
Y='r2_g1_sent'; H=fit(S,Y,'f2'); out('head','headline',H,'f2')
L['w'],L['r'],L['wr']=L.player2_gender,L.roundID,L.salient_player2gender; Pm=fit(L,'g1_sent',['w','r','wr'])
out('head','pooled product',Pm,'wr')
# P2 names
ID='r2_player2_ID'; sx=S.groupby(ID).f2.first(); print('names',len(sx),sx.sum(),'consistent',S.groupby(ID).f2.nunique().max(), 'L names',L.player2_ID.nunique())
out('P2','headline, errors by receiver',fit(S,Y,'f2',cl=ID),'f2'); out('P2','pooled, errors by receiver',fit(L,'g1_sent',['w','r','wr'],cl='player2_ID'),'wr'); out('P2','pooled, errors by sender',fit(L,'g1_sent',['w','r','wr'],cl='player1_ID'),'wr')
def resid(d,cols):
    M=np.column_stack([np.ones(len(d))]+[(d[f].values==k)*1. for f in ('village_ID','enumerator_ID') for k in np.unique(d[f])[1:]]+cols); Q,R_=np.linalg.qr(M); keep=abs(np.diag(R_))>1e-9; Q=np.linalg.qr(M[:,keep])[0]; return lambda v: v-Q@(Q.T@v)
rng=np.random.default_rng(20261230); D=9999
g=pd.factorize(S[ID],sort=True)[0]; s0=sx.sort_index().values; f=resid(S,[]); y=f(S[Y].values); G=np.eye(44)[g]; Gr=f(G); GG=Gr.T@Gr; Gy=Gr.T@y
beta=lambda s:(s@Gy)/(s@GG@s); b0=beta(s0); assert abs(b0-H['t'].b.iloc[0])<1e-8
B=np.array([beta(rng.permutation(s0)) for _ in range(D)]); out('P2','headline, new lots over 44 names',p=(1+(abs(B)>=abs(b0)-1e-12).sum())/(D+1),se=B.std())
gl=pd.factorize(L.player2_ID,sort=True)[0]; assert (np.sort(L.player2_ID.unique())==sx.sort_index().index).all()
f=resid(L,[L.r.values]); GL=np.eye(44)[gl]; A1=f(GL); A2=f(GL*L.r.values[:,None]); yl=f(L.g1_sent.values)
def bp(s): X=np.column_stack([A1@s,A2@s]); return np.linalg.lstsq(X,yl,rcond=None)[0][1]
b1=bp(s0); assert abs(b1-Pm['t'].b.wr)<1e-8
B=np.array([bp(rng.permutation(s0)) for _ in range(D)]); out('P2','pooled, new lots over 44 names',p=(1+(abs(B)>=abs(b1)-1e-12).sum())/(D+1),se=B.std())
# P3 one name
v=[]
for k in sx.index: m=fit(S[S[ID]!=k],Y,'f2'); v.append((m['t'].b.iloc[0],m['t'].p.iloc[0]))
v=np.array(v); out('P3','leave one receiver out',lo=v[:,0].min(),hi=v[:,0].max(),p=v[:,1].max(),n=int((v[:,1]<.05).sum()))
d=S.assign(e=resid(S,[S.f2.values])(S[Y].values)); a=d.groupby(ID).e; n=a.size().values; N=n.sum(); k=44
msb=(n*a.mean()**2).sum()/(k-2); msw=((d.e-a.transform('mean'))**2).sum()/(N-k); F=msb/msw
def Fs(e): m=np.bincount(g,e)/np.bincount(g); return ((np.bincount(g)*m**2).sum()/(k-2))/(((e-m[g])**2).sum()/(N-k))
ob=Fs(d.e.values); pr=[]
for _ in range(D):
    e=d.e.values.copy()
    for w in (0,1): i=np.where(S.f2.values==w)[0]; e[i]=e[rng.permutation(i)]
    pr.append(Fs(e))
out('P3','spread between names of the same sex: F',coef=ob,p=(1+(np.array(pr)>=ob).sum())/(D+1),se=float(max(0,(msb-msw)/(N/k)))**.5)
# averages of single names are not shown: each is one villager
# P4 balance
T=['r1_g1_sent','r1_g2_sent']+COV; ps=[]
for c in T:
    m=fit(S,c,'f2'); ps.append(m['t'].p.iloc[0])
    if min(S[c].sum(),(1-S[c]).sum())>=5 or S[c].nunique()>2: out('P4',c,m,'f2')
    else: print('one trait held by fewer than 5 people: not shown')
m=fit(S,'f2',T); b=m['t'].b.values; q=len(b); V=m['V'][1:1+q,1:1+q]; w=b@np.linalg.solve(V,b)/q; out('P4','joint',coef=w,p=stats.f.sf(w,q,m['df']),n=m['n'])
# P5
out('P5','round 1 amount held equal',fit(S,Y,'f2',['r1_g1_sent']),'f2'); out('P5','both round 1 amounts and 17 traits',fit(S,Y,'f2',['r1_g1_sent','r1_g2_sent']+COV),'f2')
S['chg']=S[Y]-S.r1_g1_sent; out('P5','change from round 1',fit(S,'chg','f2'),'f2')
# P6 Holm
q=[('trust',H),('share returned',fit(S,'r2_g1_returnshare','f2')),('giving',fit(S,'r2_g2_sent','f2'))]; o=sorted((m['t'].p.iloc[0],n) for n,m in q); r=0
for i,(p,n_) in enumerate(o): r=max(r,min(1,p*(3-i))); out('P6',n_,p=p,hi=r)
# P7
S['ms']=1-S.player1_gender; S['f_fs']=S.f2*S.player1_gender
out('P7','women as senders',fit(S[S.player1_gender==1],Y,'f2'),'f2'); out('P7','men as senders',fit(S[S.ms==1],Y,'f2'),'f2'); out('P7','difference women minus men',fit(S,Y,['f2','f_fs','player1_gender']),'f_fs')
# P8
S['any']=(S[Y]>0)*1.; S['hi']=(S[Y]>=20)*1.; out('P8','sent anything',fit(S,'any','f2'),'f2',mean_men=S[S.f2==0]['any'].mean()); out('P8','sent 20 or more',fit(S,'hi','f2'),'f2',mean_men=S[S.f2==0].hi.mean()); out('P8','amount among those who sent',fit(S[S[Y]>0],Y,'f2'),'f2')
# P9
E='r2_g1_share_expected'; out('P9','expected share, round 2',fit(S,E,'f2'),'f2',mean_men=S[S.f2==0][E].mean()); s=S[S[E].notna()]; out('P9','amount, people with an expectation',fit(s,Y,'f2'),'f2'); out('P9','amount, expectation held equal',fit(s,Y,'f2',[E]),'f2'); out('P9','expected share, round 1',fit(S,'r1_g1_share_expected','f1'),'f1')
# P10
for k in (1,2):
    c=[f'r{k}_return_{a}' for a in range(15,151,15)]; R[f'av{k}']=(R[c]/np.arange(15,151,15)).mean(axis=1)
    a,b=R[R.player2_gender==1][f'av{k}'],R[R.player2_gender==0][f'av{k}']; t=stats.ttest_ind(a,b,equal_var=False); ci=t.confidence_interval(); out('P10',f'share sent back by receivers, round {k}',coef=a.mean()-b.mean(),p=t.pvalue,lo=ci.low,hi=ci.high,n=len(a)+len(b),mean_men=b.mean())
# P11
L['r0']=L.r-1; L['wr0']=L.w*L.r0
for y_ in ('g1_sent','g1_returnshare','g2_sent'):
    m=fit(L,y_,['w','r0','wr0']); 
    for x in ('w','r0','wr0'): out('P11',y_+' '+x,m,x)
# P12
men=S[S.f2==0][Y]; t=H['t'].loc['f2']; out('P12','percent of amount to men',coef=100*t.b/men.mean(),lo=100*t.lo/men.mean(),hi=100*t.hi/men.mean(),mean_men=men.mean()); out('P12','standard deviations (men)',coef=t.b/men.std(),lo=t.lo/men.std(),hi=t.hi/men.std())
c=fit(S,Y,'f2',cl=ID)['t'].se.iloc[0]; out('P12','smallest effect with 80% power, senders / receivers as units',coef=2.8*t.se,se=2.8*c)
# P13
S['ly']=np.log(1+S[Y]); S['cut']=S[Y].clip(upper=40); out('P13','log(1+amount)',fit(S,'ly','f2'),'f2'); out('P13','cut at 40',fit(S,'cut','f2'),'f2')
pd.DataFrame(O).round(5).to_csv(OUT+'checks.csv',index=False)
