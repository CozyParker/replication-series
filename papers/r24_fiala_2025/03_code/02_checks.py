"""P2 to P13: the planned checks of the headline."""
from data import *
R=[]
def add(p,w,r,n='',note=''): R.append(dict(plan=p,what=w,coef=r.get('b'),se=r.get('se'),p=r.get('p'),lo=r.get('lo'),hi=r.get('hi'),n=n,note=note))
def go(p,w,s,y='missdays',C=('base_days_absent',),v='treatment',note='',wt='w',**k): f=fit(s,y,[v,*C],w=wt,**k); add(p,w,f['t'].loc[v],f['n'],note); return f
H=go('H','headline: bicycle school',d); B0=['base_days_absent']; hs=H['s']; print(H['t'],H['df'])
# P2 data
A={0:'no bicycle',1:'free',2:'paid'}; g=d.treatgroup
for a in A: q=d[g==a]; add('P2',f'girls and schools: {A[a]}',{},len(q),f"{q[SCH].nunique()} schools; {q.missdays.notna().mean():.4f} have an answer on missed days, weighted {np.average(q.missdays.notna(),weights=q.w):.4f}; {(q.status_drop==1).sum()} had left school")
for v,l in (('base_days_absent','days missed before'),('base_teased_happened','teasing before'),('base_time_to_school','length of the way before'),('missdays','days missed after')):
    s=full[v].dropna(); add('P2',f'whole numbers: {l}',{},len(s),(lambda x:'over 99% of all girls' if x>.99 else f'{x:.2f} of all girls')((s%1==0).mean()))
ans=[c for c in full if full[c].dtype.kind in 'fi' and full[c].notna().sum()>1500 and c not in ('id','one')]; key=[c for c in ans if c.startswith('base_') and c not in (SCH,)]
add('P2','rows that repeat another row in every answer from before',{},int((full[key].notna().sum(axis=1)>50).where(full[key].duplicated(),False).sum()),f'{len(key)} columns, rows with at least 50 answers'); add('P2','ids that repeat',{},int(full.id.dropna().duplicated().sum()))
add('P2','girls whose two group marks disagree',{},int(((d.treatment==1)!=(d.treatgroup>0)).sum()))
for v,l in (('base_days_absent','days missed before'),('T','teased before (0 or 1)'),('base_time_to_school','minutes to school before'),('base_age','age'),('base_grade','grade'),('base_ses','wealth index')): go('P2',f'before the bicycles, difference: {l}',d,v,(),note='no weights',wt='one')
# P3
f=go('P3','errors without districts',d,strata=False)
def jk(s,y,X,v):
    b=fit(s,y,X)['t'].b[v]; V=0; L=[]
    for h,q in s.groupby(DIS):
        P=q[SCH].unique(); e=[]
        for p in P: x=fit(s[s[SCH]!=p],y,X)['t'].b[v]; e.append(x); L.append((x,h))
        V+=(len(P)-1)/len(P)*((np.array(e)-b)**2).sum()
    se=np.sqrt(V); df=s[SCH].nunique()-s[DIS].nunique(); q=stats.t.ppf(.975,df); return dict(b=b,se=se,p=2*stats.t.sf(abs(b/se),df),lo=b-q*se,hi=b+q*se),[x for x,_ in L]
r,L=jk(hs,'missdays',['treatment']+B0,'treatment'); add('P3','jackknife, one school left out',r,len(hs))
# P4 lot redrawn
S=hs.groupby(SCH).agg(h=(DIS,'first'),t=('treatment',lambda v:v.mode()[0])); ix=S.index.get_indexer(hs[SCH]); W=hs.w.values; C=np.column_stack([np.ones(len(hs)),hs.base_days_absent]); Bc=np.linalg.inv((C*W[:,None]).T@C)
M=lambda v:v-C@(Bc@(C.T@(W*v))); ry=M(hs.missdays.values.astype(float)); co=lambda t:(lambda x:(W*x)@ry/((W*x)@x))(M(t[ix].astype(float))); b0=co(S.t.values); rng=np.random.default_rng(20261233); N=9999; k=0; cells=[np.flatnonzero(S.h.values==h) for h in S.h.unique()]
for _ in range(N):
    t=S.t.values.copy()
    for i in cells: t[i]=rng.permutation(t[i])
    k+=abs(co(t))>=abs(b0)-1e-12
add('P4','9,999 reorderings of the schools inside districts',dict(b=b0,p=(k+1)/(N+1)),len(hs),'group taken from the school')
# P5, P6
go('P5','no weights',d,wt='one'); go('P6','without days missed before',d,C=()); go('P6','only girls whose answer from before was not filled in',d[d.base_days_absent%1==0]); go('P6','district marks',d,fe=DIS); go('P6',"the authors' eleven controls",d,C=(*DEM,*B0))
# P7
d['any']=(d.missdays>0).astype(float).where(d.missdays.notna()); d['two']=(d.missdays>=2).astype(float).where(d.missdays.notna()); go('P7','missed any day',d,'any'); go('P7','missed two days or more',d,'two')
f=glm(d,'missdays',['treatment']+B0,'poisson'); r=f['t'].loc['treatment']; add('P7','count model (Poisson), log ratio',r,f['n'],f"ratio {np.exp(r.b):.4f} ({np.exp(r.lo):.4f} to {np.exp(r.hi):.4f})")
q=(d.w>0)&d.missdays.notna()&d.treatment.notna()
for t in (0,1): x=d[q&(d.treatment==t)]; add('P7',f"days missed, weighted average: {['no bicycle','bicycle'][t]}",dict(b=np.average(x.missdays,weights=x.w)),len(x),f"any day {np.average(x['any'],weights=x.w):.4f}")
# P8
d['ord']=d.beforebikes; d['Bord']=d.treatment*d.ord; go('P8','questions on absence first',d[d.ord==1]); go('P8','questions on bicycles first',d[d.ord==0]); f=fit(d,'missdays',['treatment','ord','Bord']+B0); add('P8','difference: absence first, less bicycles first',f['t'].loc['Bord'],f['n'])
# P9
m=pd.read_csv(OUT+'match.csv'); 
for j,l in ((2,'authors’ bound: highest answers in bicycle schools cut'),(3,'authors’ bound: lowest answers in bicycle schools cut')): x=m[(m.table=='A.6')&(m.column==j)].set_index('row').ours; add('P9',l,dict(b=x['Bicycle'],se=x['Bicycle, error']),int(x['girls']))
d['five']=d.missdays.mask((d.status_drop==1)&d.missdays.isna(),5.0); go('P9','girls who left school count as missing 5 days',d,'five'); d['has']=d.missdays.notna().astype(float); go('P9','has an answer on missed days (weighted)',d[d.w>0],'has',()); go('P9','left school',d,'status_drop',())
# P10
for y,l in (('TotalDaysMissedT12019','school records, 2019, first count'),('TotalDaysMissedT22019','school records, 2019, second count')): go('P10',l,d,y,(),fe='base_grade'); d['r']=d[y].notna().astype(float); go('P10','has a record: '+l,d,'r',(),wt='one')
# P11
add('P11','leave out each school: lowest',dict(b=min(L))); add('P11','leave out each school: highest',dict(b=max(L)))
for h in sorted(d[DIS].dropna().unique()): go('P11',f'without district {int(h)}',d[d[DIS]!=h]); go('P11',f'only district {int(h)}',d[d[DIS]==h])
# P12
P={}
for y,c in (('missdays','base_days_absent'),('latedays','base_days_late'),('z_maths','zbase_maths'),('z_eng','zbase_eng')): P[y]=fit(d,y,['treatment',c])['t'].p['treatment']
for y in ('status_drop','grade_trans2018'): P[y]=dydx(glm(d,y,['treatment'],'logit'),'treatment')['p']
s=pd.Series(P).sort_values(); h=np.minimum(1,np.maximum.accumulate(s.values*np.arange(6,0,-1)))
for y,a,b in zip(s.index,s.values,h): add('P12',f'Holm over six outcomes: {y}',dict(p=b),note=f'before the correction {a:.5f}')
# P13
f=fit(d,'missdays',['Pay','Nopay']+B0); add('P13','paid bicycle',f['t'].loc['Pay'],f['n']); add('P13','free bicycle',f['t'].loc['Nopay'],f['n']); add('P13','paid less free',lc(f,dict(Pay=1,Nopay=-1)),f['n'])
R=pd.DataFrame(R); R.round(5).to_csv(OUT+'checks.csv',index=False); print(R.round(4).to_string())
