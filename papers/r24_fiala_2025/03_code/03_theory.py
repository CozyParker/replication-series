"""The theory test: does a bicycle help girls more who were teased on the way before?"""
from data import *
R=[]; B0=['base_days_absent']
def add(i,w,r,n='',note=''): R.append(dict(look=i,what=w,coef=r.get('b'),se=r.get('se'),p=r.get('p'),lo=r.get('lo'),hi=r.get('hi'),n=n,note=note))
f=fit(d,'missdays',['treatment','T','BT']+B0); M=f['t'].loc['BT']; add('Main','product: bicycle x teased before',M,f['n']); s=f['s']
v='Supported' if M.b<0 and M.p<.05 else 'Contradicted' if M.b>0 and M.p<.05 else 'Not supported'; open(OUT+'verdict.txt','w').write(v+'\n')
# T1
add('T1','effect: never teased before',f['t'].loc['treatment'],int((s['T']==0).sum())); add('T1','effect: teased before',lc(f,dict(treatment=1,BT=1)),int((s['T']==1).sum())); add('T1','teased before, no bicycle: more days missed',f['t'].loc['T'],f['n'])
x=whole(d.base_teased_happened); d['L1']=(x==1).astype(float).where(x.notna()); d['L2']=(x>=2).astype(float).where(x.notna()); d['BL1']=d.L1*d.treatment; d['BL2']=d.L2*d.treatment
g=fit(d,'missdays',['treatment','L1','L2','BL1','BL2']+B0); 
for l,w,q in (('never',dict(treatment=1),(g['s'].L1+g['s'].L2)==0),('not often',dict(treatment=1,BL1=1),g['s'].L1==1),('often or all the time',dict(treatment=1,BL2=1),g['s'].L2==1)): add('T1',f'three steps, effect: {l}',lc(g,w),int(q.sum()))
for b in (0,1):
    for t in (0,1): q=s[(s['T']==b)&(s.treatment==t)&(s.w>0)]; add('T1',f"days missed: {['never teased','teased'][b]}, {['no bicycle','bicycle'][t]}",dict(b=np.average(q.missdays,weights=q.w)),len(q))
# T2
d['hr']=d.base_time_to_school/60; d['hrc']=d.hr-d.hr.mean(); d['Bhr']=d.treatment*d.hrc; h=fit(d,'missdays',['treatment','T','BT','hrc','Bhr']+B0); add('T2','teased, with length in hours',h['t'].loc['BT'],h['n']); add('T2','length in hours, with teased',h['t'].loc['Bhr'],h['n'])
h=fit(d,'missdays',['treatment','T','BT','td2','td3','dis_ter2','dis_ter3']+B0); add('T2','teased, with thirds of the way',h['t'].loc['BT'],h['n']); add('T2','middle third, with teased',h['t'].loc['td2'],h['n']); add('T2','top third, with teased',h['t'].loc['td3'],h['n'])
h=fit(d[d['T'].notna()],'missdays',['treatment','hrc','Bhr']+B0); add('T2','length in hours, alone',h['t'].loc['Bhr'],h['n'])
# T3
X=['treatment','T','BT']
for c in ('base_age','base_grade','base_ses'): z=(d[c]-d[c].mean())/d[c].std(); d['z'+c]=z; d['Bz'+c]=z*d.treatment; X+=['z'+c,'Bz'+c]
h=fit(d,'missdays',X+B0); add('T3','teased, with age, grade and wealth',h['t'].loc['BT'],h['n'])
# T4
S=d.groupby(SCH)['T'].agg(['sum','count']); k=d[SCH]; d['oth']=((k.map(S['sum'])-d['T'].fillna(0))/(k.map(S['count'])-d['T'].notna()))-.35; d['Both']=d.oth*d.treatment; h=fit(d,'missdays',['treatment','oth','Both']+B0); add('T4','share of other girls in the school teased, from 0 to 1',h['t'].loc['Both'],h['n'],f"shares from {S['sum'].div(S['count']).min():.3f} to {S['sum'].div(S['count']).max():.3f}")
# T5
for y,c,fe in (('latedays',['base_days_late'],None),('missedsafety',[],None),('teased',[],None),('status_drop',[],None),('TotalDaysMissedT12019',[],'base_grade'),('TotalDaysMissedT22019',[],'base_grade')):
    h=fit(d,y,['treatment','T','BT']+c,fe=fe); add('T5',f'product, {y}',h['t'].loc['BT'],h['n'],f"never teased {h['t'].b['treatment']:.4f}, teased {lc(h,dict(treatment=1,BT=1))['b']:.4f}")
# T6
h=glm(d,'missdays',['treatment','T','BT']+B0,'poisson'); r=h['t'].loc['BT']; add('T6','ratio of ratios (Poisson), log',r,h['n'],f"ratio {np.exp(r.b):.4f} ({np.exp(r.lo):.4f} to {np.exp(r.hi):.4f}); never teased {np.exp(h['t'].b['treatment']):.4f}, teased {np.exp(h['t'].b['treatment']+r.b):.4f}")
# T7
W=s.w.values; Q=s.groupby(SCH).agg(h=(DIS,'first'),t=('treatment',lambda v:v.mode()[0])); ix=Q.index.get_indexer(s[SCH]); T=s['T'].values; C=np.column_stack([np.ones(len(s)),s.base_days_absent,T]); y=s.missdays.values.astype(float); sw=np.sqrt(W)
def co(t): a=np.column_stack([C,t[ix],t[ix]*T]); return np.linalg.lstsq(a*sw[:,None],y*sw,rcond=None)[0][-1]
b0=co(Q.t.values.astype(float)); rng=np.random.default_rng(20261234); N=9999; k=0; cells=[np.flatnonzero(Q.h.values==h) for h in Q.h.unique()]
for _ in range(N):
    t=Q.t.values.astype(float).copy()
    for i in cells: t[i]=rng.permutation(t[i])
    k+=abs(co(t))>=abs(b0)-1e-12
add('T7','9,999 reorderings of the schools inside districts',dict(b=b0,p=(k+1)/(N+1)),len(s))
V=0; E=[]
for h_,q in s.groupby(DIS):
    P=q[SCH].unique(); e=np.array([fit(s[s[SCH]!=p],'missdays',['treatment','T','BT']+B0)['t'].b['BT'] for p in P]); E+=list(e); V+=(len(P)-1)/len(P)*((e-M.b)**2).sum()
se=np.sqrt(V); c=stats.t.ppf(.975,f['df']); add('T7','jackknife by school',dict(b=M.b,se=se,p=2*stats.t.sf(abs(M.b/se),f['df']),lo=M.b-c*se,hi=M.b+c*se),len(s),f'each school left out: {min(E):.4f} to {max(E):.4f}')
# T8
d['has']=d.missdays.notna().astype(float); h=fit(d[d.w>0],'has',['treatment','T','BT']); add('T8','has an answer on missed days, product',h['t'].loc['BT'],h['n'],f"never teased {h['t'].b['treatment']:.4f}, teased {lc(h,dict(treatment=1,BT=1))['b']:.4f}")
# T9
h=fit(d,'missdays',['treatment','T','BT']); add('T9','without days missed before',h['t'].loc['BT'],h['n'])
q=d.assign(b=whole(d.base_days_absent)); h=fit(q,'b',['T'],w='one'); add('Before','days missed before the bicycles: teased less never teased',h['t'].loc['T'],h['n'],'no weights')
R=pd.DataFrame(R); R.round(5).to_csv(OUT+'theory.csv',index=False); print(R.round(4).to_string()); print(v)
