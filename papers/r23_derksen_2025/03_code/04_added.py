"""Looks added after the lock. Labelled as added later in every text."""
from data import *
d['wait']=(d.h_test_date-d.date_interview).dt.days; R=[]
def add(l,w,r,n=1232,note=''): R.append(dict(look=l,what=w,coef=r['b'],se=r.get('se'),p=r.get('p'),lo=r.get('lo'),hi=r.get('hi'),n=n,note=note))
def row(f,k): t=f['t'].loc[k]; return dict(b=t.b,se=t.se,p=t.p,lo=t.lo,hi=t.hi)
for k in (7,14,21,30,45,60,90):
    y=f't{k}'; d[y]=((d.h_test==1)&(d.wait<=k)).astype(int); f=fit(d,y,G+X2); add('A1',f'tested within {k} days: appointment',row(f,'Aonly'),note='rates: '+', '.join(f'{NAMES[a]} {d[y][d.arm==a].mean():.4f}' for a in range(4)))
    add('A1',f'tested within {k} days: stake',row(f,'HConly'))
X_=[x for x in X2 if x not in ('evertested','timestested','dummyout_timestested')]
c=d[d.arm==0]; add('A2','past tests (Z) and testing, no offer, controls without past tests',row(fit(c,'h_test',['Z']+X_),'Z'),len(c)); s=d[d.A==1]; add('A2','past tests (Z) and signing up, controls without past tests',row(fit(s,'A_ATET',['Z']+X_),'Z'),len(s))
for l,q in (('0 to 3',d.timestested<3.5),('4 or more',d.timestested>=3.5)):
    r=[d.h_test[q&(d.arm==i)].mean() for i in (0,1)]; add('A3',f'ratio of testing rates, appointment to no offer: {l} past tests',dict(b=r[1]/r[0]),int((q&(d.arm<2)).sum()))
q=(d.A==1)&(d.HC==0)&(d.A_ATET==1)&(d.h_test==1)&(d.r_missing!=1); add('A4','of those who tested in the appointment group, on the very day (new date if moved)',dict(b=(d.days_s[q]==0).mean()),int(q.sum()))
day=d.date_interview.rank(method='dense').astype(int)
for cut in range(10,20):
    S=d.assign(l=(day>cut).astype(int)); q=['l']
    for g in G: S['l'+g]=S[g]*S.l; q.append('l'+g)
    f=fit(S,'h_test',G+q+X2); add('A5',f'met after the first {cut} of 29 days, less before',row(f,'lAonly'),note=f"before {f['t'].b.Aonly:.3f}, after {f['t'].b.Aonly+f['t'].b.lAonly:.3f}")
S=d.assign(l=z(day)); q=['l']
for g in G: S['l'+g]=S[g]*S.l; q.append('l'+g)
add('A5','straight trend over the days, for one standard deviation',row(fit(S,'h_test',G+q+X2),'lAonly'))
# the lists of the lot were drawn by interviewer and day (Appendix B.1)
rng=np.random.default_rng(20261232); N=9999; ce=[v for v in d.groupby(['enum','date_interview']).indices.values()]; X=np.column_stack([np.ones(len(d)),d[X2]]).astype(float); X=X[:,prep(X)]; Q,_=np.linalg.qr(X); M=lambda v: v-Q@(Q.T@v); ry=M(d.h_test.values.astype(float)); a0=d.arm.values
cf=lambda a: np.linalg.lstsq(M(np.column_stack([a==1,a==2,a==3]).astype(float)),ry,rcond=None)[0]; b0=cf(a0); k=np.zeros(3)
for _ in range(N):
    a=a0.copy()
    for i in ce: a[i]=rng.permutation(a[i])
    k+=abs(cf(a))>=abs(b0)-1e-12
for i in range(3): add('A6',f'{NAMES[i+1]}: 9,999 reorderings by interviewer and day ({len(ce)} cells)',dict(b=b0[i],p=(k[i]+1)/(N+1)))
# the curves of the pictures, in whole percent
for w in range(14):
    for i in (0,1,2): add('A7',f'taken the test within {w} weeks, percent: {NAMES[i]}',dict(b=round(100*((d.h_test==1)&(d.wait<=7*w))[d.arm==i].mean())),int((d.arm==i).sum()))
R=pd.DataFrame(R); R.round(5).to_csv(OUT+'added.csv',index=False); print(R.round(4).to_string())
