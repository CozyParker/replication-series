"""P3 to P12."""
from data import *
R=[]
def add(ck,what,f=None,n='Aonly',r=None,note='',**k):
    if f is not None: t=f['t'].loc[n]; r=dict(b=t.b,se=t.se,p=t.p,lo=t.lo,hi=t.hi); k['n']=f['n']
    R.append(dict(check=ck,what=what,coef=r['b'],se=r.get('se'),p=r.get('p'),lo=r.get('lo'),hi=r.get('hi'),n=k.get('n'),note=note))
H=fit(d,'h_test',G+X2); add('head','headline: appointment only',H); [add('head',NAMES[i+1],H,g) for i,g in enumerate(G) if i]
add('P3','HC3',fit(d,'h_test',G+X2,'HC3')); add('P3','by day of the survey (29)',fit(d,'h_test',G+X2,'cluster','date_interview')); add('P3','by interviewer (10)',fit(d,'h_test',G+X2,'cluster','enum'))
# P4 and P10: reorderings of the groups
rng=np.random.default_rng(20261230); N=9999; y=d.h_test.values.astype(float); arm=d.arm.values; Xr=d[X2].values.astype(float); A=np.column_stack([np.ones(len(d)),Xr]); A=A[:,prep(A)]; Q,_=np.linalg.qr(A); M=lambda v: v-Q@(Q.T@v); ry=M(y)
def coef(a): D=M(np.column_stack([a==1,a==2,a==3]).astype(float)); return np.linalg.lstsq(D,ry,rcond=None)[0]
b0=coef(arm); day=[np.flatnonzero(d.date_interview.values==t) for t in d.date_interview.unique()]; c1=np.zeros(4); c2=np.zeros(3)
Dd=d.D.values.astype(float)
def gap(a):
    """Difference of the appointment effect: men who wanted the stake less men who did not. The second group learns of the appointment only."""
    k=lambda m,q: y[m&q].mean(); return (k(a==1,Dd==1)-k(a==0,Dd==1))-(k(np.isin(a,(1,3)),Dd==0)-k(np.isin(a,(0,2)),Dd==0))
g0=gap(arm); cg=0
SD=[]
for v in [x for x in X2 if x!='cd_finaldecision']: d['s_'+v]=z(d[v]); SD.append('s_'+v)
# reorder within men who wanted the stake and within those who did not, so that each keeps his own testing level
wi=[np.flatnonzero(Dd==1),np.flatnonzero(Dd==0)]
for _ in range(N):
    q=coef(rng.permutation(arm)); c1+=np.append(abs(q),abs(q[0]-q[1]))>=np.append(abs(b0),abs(b0[0]-b0[1]))-1e-12
    a=arm.copy()
    for i in day: a[i]=rng.permutation(a[i])
    c2+=abs(coef(a))>=abs(b0)-1e-12
    a=arm.copy()
    for i in wi: a[i]=rng.permutation(a[i])
    cg+=abs(gap(a))>=abs(g0)-1e-12
for i in range(3): add('P4',f'{NAMES[i+1]}: 9,999 reorderings among all men',r=dict(b=b0[i],p=(c1[i]+1)/(N+1)),n=len(d)); add('P4',f'{NAMES[i+1]}: 9,999 reorderings inside each day',r=dict(b=b0[i],p=(c2[i]+1)/(N+1)),n=len(d))
add('P4','appointment less stake: 9,999 reorderings among all men',r=dict(b=b0[0]-b0[1],p=(c1[3]+1)/(N+1)),n=len(d))
add('P5','no controls',fit(d,'h_test',G)); add('P5','all further answers added',fit(d,'h_test',G+X2+C4)); add('P5','appointment and no offer only',fit(d[d.arm<2],'h_test',['Aonly']+X2))
add('P6','men with wrong answers counted as tested',fit(d,'h_test_impostor',G+X2)); add('P6','any use of the voucher',fit(d,'h_voucher',G+X2))
for v,nm in (('enum','interviewer'),('clinic','preferred clinic'),('date_interview','day of the survey')):
    q=[(fit(d[d[v]!=u],'h_test',G+X2)['t'].loc['Aonly']) for u in d[v].unique()]; b=[t.b for t in q]; add('P7',f'leave out each {nm}: smallest',r=dict(b=min(b),p=max(t.p for t in q)),n=len(b),note='p is the largest'); add('P7',f'leave out each {nm}: largest',r=dict(b=max(b)),n=len(b))
d['wait']=(d.h_test_date-d.date_interview).dt.days
for k in (14,30,60): d[f't{k}']=((d.h_test==1)&(d.wait<=k)).astype(int); add('P8',f'tested within {k} days',fit(d,f't{k}',G+X2),note=f'no offer {d[f"t{k}"][d.arm==0].mean():.3f}')
print('tested without a date:',int(((d.h_test==1)&d.wait.isna()).sum()),'| wait',d.wait[d.h_test==1].describe().round(1).to_dict())
days=sorted(d.date_interview.unique()); mid=np.median(d.date_interview.astype('int64')); d['late']=(d.date_interview.astype('int64')>mid).astype(int)
for g in G: d[g+'_l']=d[g]*d.late
f=fit(d,'h_test',G+[g+'_l' for g in G]+['late']+X2); add('P8','met in the first half',f); add('P8','met in the second half',r=lc(f,dict(Aonly=1,Aonly_l=1)),n=f['n']); add('P8','difference',f,'Aonly_l')
print('first half to',d.date_interview[d.late==0].max(),'days',d.date_interview.min(),d.date_interview.max(),'last test',d.h_test_date.max(),d.late.mean())
# P9: unseen tests among men without an offer who are not seen to test
un=np.flatnonzero((arm==0)&(y==0)); y1=[]
def nb(m,rep=200):
    o=[]
    for _ in range(rep): d['yy']=y; d.loc[d.index[rng.choice(un,m,replace=False)],'yy']=1; t=fit(d,'yy',G+X2)['t'].loc['Aonly']; o.append((t.b,t.p))
    return np.median(o,axis=0)
for target,j,cmp in (('no longer significant',1,lambda v:v[1]>.05 or v[0]<0),('zero',0,lambda v:v[0]<=0)):
    lo,hi=0,len(un)
    while lo<hi:
        m=(lo+hi)//2
        if cmp(nb(m)): hi=m
        else: lo=m+1
    add('P9',f'unseen tests needed: {target}',r=dict(b=lo),n=301,note=f'{lo/301:.3f} of men without an offer; seen: {int(y[arm==0].sum())}')
f=fit(d,'h_test',['D','Aonly_D','HConly_D','A_D_HC','N','A_N']+SD,const=False); add('P10','wanted the stake, less did not (Table 4, column 2)',r=lc(f,dict(Aonly_D=1,A_N=-1)),n=len(d)); add('P10','the same, no controls, 9,999 reorderings',r=dict(b=g0,p=(cg+1)/(N+1)),n=len(d))
m=lambda q: d.h_test[q].mean(); a1,a0=m((d.arm==1)&(d.D==1)),m((d.arm==0)&(d.D==1)); n1,n0=m((d.A==1)&(d.D==0)),m((d.A==0)&(d.D==0)); print('rates: wanted',a0,a1,'| did not',n0,n1)
import statsmodels.api as sm
E=np.column_stack([np.ones(len(d)),d.D,d.Aonly_D,d.HConly_D,d.A_D_HC,d.A_N]).astype(float); q=sm.GLM(y,E,family=sm.families.Poisson()).fit(cov_type='HC1'); w=np.array([0,0,1,0,0,-1]); b=w@q.params; s=np.sqrt(w@q.cov_params()@w)
add('P10','ratio of ratios (Poisson, no controls), in logarithms',r=dict(b=b,se=s,p=2*stats.norm.sf(abs(b/s)),lo=b-1.96*s,hi=b+1.96*s),n=len(d),note=f'ratio wanted {a1/a0:.2f}, did not {n1/n0:.2f}')
p=H['t'].p[G].sort_values(); prev=0
for i,(k,v) in enumerate(p.items()): prev=max(prev,min(1,v*(3-i))); add('P11',f'Holm: {k}',r=dict(b=H['t'].b[k],p=prev),n=3)
t=H['t'].loc['Aonly']; add('P12','extra tests for 100 offers',r=dict(b=100*t.b,se=100*t.se,lo=100*t.lo,hi=100*t.hi),n=len(d)); o=d[(d.arm==1)&(d.A_ATET==1)]; add('P12','signed up (appointment only)',r=dict(b=d.A_ATET[d.arm==1].mean()),n=329); add('P12','signed up and not seen to test',r=dict(b=1-o.h_test.mean()),n=len(o)); o=d[(d.HC==1)&(d.D==1)]; add('P12','put money at stake and did not come (both stake groups)',r=dict(b=1-o.h_voucher.mean()),n=len(o))
R=pd.DataFrame(R); R.round(5).to_csv(OUT+'checks.csv',index=False); print(R.round(4).to_string())
