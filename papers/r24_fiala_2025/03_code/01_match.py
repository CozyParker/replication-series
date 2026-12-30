"""P1: our numbers against the authors' result files (Tables 1 to 8, A.5, A.6, B.1 to B.6)."""
from data import *
R=[]
def cells(name):
    s=open(f'{SRC}/Table {name}.tex').read(); s=s.split('\\hline' if name=='A.5' else '\\midrule',1)[1]; s=re.sub(r'\\sym\{[^}]*\}|\\midrule|\\hline|\\addlinespace|\\multicolumn\{1\}\{c\}|[{}]|\\bottomrule.*' if name=='A.5' else r'\\sym\{[^}]*\}|\\midrule|\\addlinespace|\\bottomrule.*','',s,flags=re.S); L=[]
    for r in s.split('\\\\'):
        c=[x.strip() for x in re.sub(r'\[1em\]','',r).split('&')]
        if len(c)>1: L.append((c[0],[re.sub(r'[()]','',x) for x in c[1:]]))
    assert L,f'Table {name}: no rows were read'
    return L
def put(tab,row,col,printed,ours):
    if printed in ('','.') : return
    k=len(printed.split('.')[1]) if '.' in printed else 0; p=float(printed); R.append(dict(table=tab,row=row,column=col,printed=printed,ours=round(float(ours),6),match=abs(p-ours)<=.5*10**-k+1e-6,within_one_unit=abs(p-ours)<=1.5*10**-k+1e-6))
def check(tab,ours):
    """ours: list of rows (label, values), in the order of the file."""
    T=[r for r in cells(tab) if any(re.match(r'^-?[\d.]+$',x) for x in r[1])]; assert len(T)==len(ours),(tab,len(T),len(ours),[r[0] for r in T])
    for (l,c),(lab,v) in zip(T,ours): assert len(c)==len(v),(tab,l,len(c),len(v)); [put(tab,lab,j+1,a,b) for j,(a,b) in enumerate(zip(c,v)) if a!='']
cm=lambda y,q=None:F0[y][(F0.treatgroup==0)&(True if q is None else F0.dis_ter1==1)].mean()   # the authors' control means: no weights, and with the few girls without a school code
F0=full.copy()
def rows(F,names,labs):
    o=[]
    for n,l in zip(names,labs): o+=[(l,[f(n)['b'] for f in F]),(l+', error',[f(n)['se'] for f in F])]
    return o
co=lambda f:(lambda n:f['t'].loc[n]); PL=['Payment','No payment']; pdif=lambda f:lc(f,dict(Pay=1,Nopay=-1))['p']
def panels(tab,M,D=[],after=False,cma=True):
    """M: (outcome, controls pooled, controls by arm, sample)."""
    s=lambda q:d if q is None else d[q]
    a=[fit(s(m[3]),m[0],['treatment']+D+m[1],fe=m[4] if len(m)>4 else None) for m in M]; b=[fit(s(m[3] if len(m)<7 else None),m[0],['Pay','Nopay']+D+m[2],fe=m[5] if len(m)>5 else None) for m in M]; c=[cm(m[0]) for m in M]
    check(tab,rows([co(f) for f in a],['treatment'],['Bicycle'])+[('girls',[f['n'] for f in a])]+([('control mean',c)] if cma else [])+rows([co(f) for f in b],['Pay','Nopay'],PL)+[('girls, by arm',[f['n'] for f in b]),('control mean, by arm',c),('paid = free, p',[pdif(f) for f in b])])
FS=[('access',[]),('elapsedtime_school',['base_time_to_school']),('index_safe',[]),('teased',[]),('missedsafety',[])]
panels('1',[(y,c,c,None) for y,c in FS])
TU='time_schoolwork time_extra_activities time_homework time_familywork time_ownwork time_friends'.split()
for t in TU: d[t]=d[t].where(d[t]>=0)
for tab,D in (('2',[]),('B.2',DEM)):
    a=[glm(d,y,['treatment']+D,'ologit') for y in TU]; b=[glm(d,y,['Pay','Nopay']+D,'ologit') for y in TU]; od=lambda f:(lambda n:dict(b=np.exp(f['t'].b[n]),se=np.exp(f['t'].b[n])*f['t'].se[n]))
    check(tab,rows([od(f) for f in a],['treatment'],['Bicycle, odds'])+[('girls',[f['n'] for f in a])]+rows([od(f) for f in b],['Pay','Nopay'],PL)+[('girls, by arm',[f['n'] for f in b]),('paid = free, p',[pdif(f) for f in b])])
def emp(first): 
    M=[(first,['index_base_empowerment'],['index_base_empowerment'],None)]+[(f'index_{x}',[f'index_base_{x}',f'imp_{x}'],[f'index_base_{x}',f'imp_{x}'],None) for x in 'mobility2 aspirations locus fertility'.split()]+[('index_barg2',['index_base_barg','imp_barg2'],['index_base_barg','imp_barg2'],None)]
    return M+[('index_prosoc',['index_base_prosoc'],['index_base_prosoc','imp_prosoc'],d.prosocial.notna(),None,None,1)]+[('index_selfimage',['index_base_selfimage','imp_selfimage'],['index_base_selfimage','imp_selfimage'],None)]
panels('3',emp('index_empowerment3'),cma=False)
M=emp('index_empowerment'); i=6; M[i]=('index_prosoc',['index_base_prosoc'],['index_base_prosoc','imp_prosoc'],d.prosocial.notna(),None,None,1)
# in B.3, column 7, the pooled row has no controls (the authors' code)
panB=[]
def b3():
    a=[fit(d[m[3]] if m[3] is not None else d,m[0],['treatment']+([] if k==6 else DEM)+m[1]) for k,m in enumerate(M)]; b=[fit(d,m[0],['Pay','Nopay']+DEM+m[2]) for m in M]; c=[cm(m[0]) for m in M]
    check('B.3',rows([co(f) for f in a],['treatment'],['Bicycle'])+[('girls',[f['n'] for f in a])]+rows([co(f) for f in b],['Pay','Nopay'],PL)+[('girls, by arm',[f['n'] for f in b]),('control mean, by arm',c),('paid = free, p',[pdif(f) for f in b])])
b3()
ED=[('missdays','base_days_absent'),('latedays','base_days_late'),('status_drop',None),('grade_trans2018',None),('z_maths','zbase_maths'),('z_eng','zbase_eng')]
for tab,D in (('4',[]),('B.4',DEM)):
    a=[];b=[];p=[];na=[];nb=[]
    for y,c in ED:
        if c: f=fit(d,y,['treatment']+D+[c]); g=fit(d,y,['Pay','Nopay']+D+[c]); a.append(co(f)); b.append(co(g)); p.append(pdif(g))
        else: f=glm(d,y,['treatment']+D,'logit'); g=glm(d,y,['Pay','Nopay']+D,'logit'); a.append(lambda n,f=f:dydx(f,n)); b.append(lambda n,g=g:dydx(g,n)); p.append(np.nan)
        na.append(f['n']); nb.append(g['n'])
    c=[cm(y) for y,_ in ED]; check(tab,rows(a,['treatment'],['Bicycle'])+[('girls',na),('control mean',c)]+rows(b,['Pay','Nopay'],PL)+[('girls, by arm',nb),('control mean, by arm',c),('paid = free, p',p)])
panels('5',[(y,[],['base_grade'],None,'base_grade') for y in 'dropout2019_v2 grade_trans2019_2 dropout_2020 grade_trans2020_2 dropout_2021 grade_trans2021'.split()])
panels('6',[(y,[],[],None,'base_grade','base_grade') for y in 'TotalDaysMissedT12019 TotalDaysMissedT22019 DaysmissedT12020 TDaysMissedT12021'.split()])
H=['treatment','td2','td3','dis_ter2','dis_ter3']; HL=['Bicycle','x middle third','x top third','Middle third','Top third']
E7=[('access',[]),('missdays',['base_days_absent']),('elapsedtime_school',['base_time_to_school']),('latedays',['base_days_late']),('z_maths',['zbase_maths']),('z_eng',['zbase_eng'])]
E8=[(f'index_{x}',[f'index_base_{b}',f'imp_{x}']) for x,b in (('mobility','mobility'),('aspirations','aspirations'),('locus','locus'),('fertility','fertility'),('barg2','barg'),('prosoc','prosoc'),('selfimage','selfimage'))]
for tab,E,D in (('7',E7,[]),('8',E8,[]),('B.5',E7,DEM),('B.6',E8,DEM)):
    a=[fit(d,y,H+c+D) for y,c in E]; check(tab,rows([co(f) for f in a],H,HL)+[('girls',[f['n'] for f in a]),('control mean, bottom third',[cm(y,1) for y,_ in E])])
# B.1: pooled and by arm in turns
T=cells('B.1'); a=[]
for y,c in FS: a+=[('p',fit(d,y,['treatment']+DEM+c),y),('a',fit(d,y,['Pay','Nopay']+DEM+c),y)]
g=lambda n,k,i:[f['t'].loc[n,k] if t==i else np.nan for t,f,_ in a]
check('B.1',[('Bicycle',g('treatment','b','p')),('Bicycle, error',g('treatment','se','p')),('Payment',g('Pay','b','a')),('Payment, error',g('Pay','se','a')),('No payment',g('Nopay','b','a')),('No payment, error',g('Nopay','se','a')),('girls',[f['n'] for _,f,_ in a]),('control mean',[cm(y) for *_,y in a]),('paid = free, p',[pdif(f) if t=='a' else np.nan for t,f,_ in a])])
# A.6: bounds as the authors build them. Stata's percentile: the next value up, or the middle of two
def pct(v,p): v=np.sort(v.dropna().values); k=len(v)*p/100; return (v[int(round(k))-1]+v[int(round(k))])/2 if abs(k-round(k))<1e-9 else v[int(np.ceil(k))-1]
a=[]
for y,c in (('missdays','base_days_absent'),('latedays','base_days_late'),('elapsedtime_school','base_time_to_school'),('z_maths','zbase_maths'),('z_eng','zbase_eng')):
    v=full[y][full.treatment==1]
    for q in (d,F0): q[y+'_high']=q[y].mask((q.treatment==1)&(q[y]>pct(v,95.7))); q[y+'_low']=q[y].mask((q.treatment==1)&(q[y]<pct(v,4.3)))
    for z in (y,y+'_high',y+'_low'): a.append((fit(d,z,['treatment']+DEM+[c]),cm(z)))
check('A.6',rows([co(f) for f,_ in a],['treatment'],['Bicycle'])+[('girls',[f['n'] for f,_ in a]),('R squared',[f['r2'] for f,_ in a]),('control mean',[c for _,c in a])])
# A.5, first column: every number in it
f=fit(d,'endline_attrition',['Nopay','Pay']); K=cells('A.5'); c=co(f); ip=[n for n in f['t'].index if n not in ('Nopay','Pay')][0]
A5=[('treatgroup==     1.0000','No payment',c('Nopay')),('treatgroup==     2.0000','Payment',c('Pay')),('Constant','Constant',c(ip))]; seen=0
for l,lab,v in A5:
    k=[i for i,(x,y) in enumerate(K) if x==l][0]; put('A.5',lab,1,K[k][1][0],v['b']); put('A.5',lab+', error',1,K[k+1][1][0],v['se'])
g=lambda k:(lambda q:np.average(q.endline_attrition,weights=q.w))(d[(d.treatgroup==k)&d.endline_attrition.notna()])   # the means of this table are weighted
for l,v in {'Observations':f['n'],'Control mean':g(0),'No Payment Arm mean':g(1),'Payment Arm mean':g(2),'Payment Arm = Control (p-value)':c('Pay')['p'],'No Payment Arm = Control (p-value)':c('Nopay')['p'],'Payment Arm = No Payment Arm (p-value)':pdif(f)}.items(): put('A.5',l,1,dict(K)[l][0],v)
assert {r['table'] for r in R}==set('1 2 3 4 5 6 7 8 A.5 A.6 B.1 B.2 B.3 B.4 B.5 B.6'.split()) and sum(r['table']=='A.5' for r in R)==13
R=pd.DataFrame(R); R.to_csv(OUT+'match.csv',index=False)
print(R.groupby('table').agg(numbers=('match','size'),match=('match','sum'),near=('within_one_unit','sum'))); print(len(R),R.match.sum()); print(R[~R.match].to_string())
