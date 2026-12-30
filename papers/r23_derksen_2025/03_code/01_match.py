"""P1 and P2: the numbers of the manuscript of 10 June 2024, read from the authors' result files, which hold the same tables."""
from data import *
import re, csv
R=[]
def tab(f): return [[re.sub(r'^="?|"$','',c) for c in r] for r in csv.reader(open(f'{SRC}/Tables/{f}.csv',encoding='latin1'))]
def num(s): m=re.search(r'-?\d*\.\d+|-?\d+',s.replace(',','')); return m.group() if m else None
def c(t,row,col,pr,ours):
    dg=len(pr.split('.')[1]) if '.' in pr else 0; u=10.**-dg; R.append(dict(table=t,row=row,column=col,printed=pr,ours=round(float(ours),6),match=bool(abs(round(float(ours),dg)-float(pr))<u/2),within_one_unit=bool(abs(round(float(ours),dg)-float(pr))<1.5*u)))
def read(f,col):
    """Rows of one column: name -> (number, number in the row below)."""
    r=tab(f); o={}
    for i,x in enumerate(r):
        if x and x[0].strip() and len(x)>col and num(x[col]): o[x[0].strip()]=(num(x[col]),num(r[i+1][col]) if i+1<len(r) and len(r[i+1])>col else None)
    return o
def check(t,f,col,rows,fitted,y):
    o=read(f,col)
    for nm,v in rows.items(): p=o[nm]; c(t,nm,col,p[0],v[0]); c(t,nm+', error',col,p[1],v[1])
    for a in ('N','Adjusted R-squared'):
        if a in o: c(t,a,col,o[a][0],fitted['n'] if a=='N' else fitted['ar2'])
    if 'Control-group mean' in o: c(t,'Control-group mean',col,o['Control-group mean'][0],d[y][d.arm==0].mean())
T=lambda f,n:(f['t'].b[n],f['t'].se[n]); L=lambda f,w:(lambda r:(r['b'],r['se']))(lc(f,w))
# third set of controls, as named in the manuscript (footnote 17)
w=d.testwillingness_score; d['w_rav']=np.where(w>=0,np.log(w+np.sqrt(w**2+1))-np.log(2),.5*(np.exp(w)-np.exp(-w))-np.log(2)); d['ever_D']=d.evertested*d.D; d['part_D']=d.totalpartners12*d.D; LA=['w_rav','ever_D','part_D']
sets={1:[],2:X2,3:LA+FE}
for t,f_,y,off in (('2','T2_ITT','h_test',0),('D10','AT10_Effects_on_Vouchers','h_voucher',0),('D10','AT10_Effects_on_Vouchers','h_vonly',4),('D11','AT11_Impostors','h_test_impostor',0)):
    for col,X in sets.items():
        if col==3 and t!='2': continue
        f=fit(d,y,G+X,se='HC0' if col==3 else 'HC1'); o=read(f_,col+off); n=list(o); ab=[k for k in n if k.startswith('A only - HC') or k.startswith('Aonly - HC')][0]
        rows={'Appointment (A) only':T(f,'Aonly'),'Hard Commitment (HC) only':T(f,'HConly'),'A and HC':T(f,'A_HC'),ab:L(f,dict(Aonly=1,HConly=-1))}
        if t=='2': rows.update({'A and HC - HC only':L(f,dict(A_HC=1,HConly=-1)),'A and HC - A only':L(f,dict(A_HC=1,Aonly=-1))})
        check(t+(' (three named controls)' if col==3 else ''),f_,col+off,rows,f,y)
for col in (1,2):
    f=fit(d,'h_test',['A','HC']+sets[col]); check('D5','AT5_ITT_short',col,{'Appointment (A)':T(f,'A'),'Hard Commitment (HC)':T(f,'HC'),'A - HC':L(f,dict(A=1,HC=-1))},f,'h_test')
# Table 3
def iv(y,en,ins,X):
    A=lambda e: np.column_stack([np.ones(len(d)),d[[e]+X].values.astype(float)]); Z=A(ins); k=prep(Z); Z=Z[:,k]; W=A(en)[:,k]; v=d[y].values; P=Z@np.linalg.solve(Z.T@Z,Z.T@W); B=np.linalg.inv(P.T@W); b=B@(P.T@v); e=v-W@b; u=P*e[:,None]; V=B@(u.T@u)@B.T; n,m=W.shape; r2=1-e@e/((v-v.mean())**2).sum(); return dict(b=b[1],se=np.sqrt(V[1,1]),ar2=1-(1-r2)*(n-1)/(n-m),n=n)
for col in (1,2):
    q=iv('h_test','Aonly_ATET','Aonly',['HConly','A_HC']+sets[col]); check('3','T3_IV_for_Appointments',col,{'Appointment only ATET':(q['b'],q['se'])},q,'h_test')
    f=fit(d,'A_ATET',G+sets[col]); check('3, first stage','T3_IV_1ststage',col,{'Appointment only':T(f,'Aonly')},f,'A_ATET'); g=fit(d,'Aonly_ATET',G+sets[col]); c('3, first stage','Effective F',col,read('T3_IV_1ststage',col)['Effective F-Statistic'][0],g['t'].t.Aonly**2)  # of the two-stage model: signed up in the appointment-only group (found by the audit)
# Table 4 and D6
SD=[]
for v in [x for x in K if x!='cd_finaldecision']+FE: d['s_'+v]=z(d[v]); SD.append('s_'+v)
d['D_A']=d.D*d.A; d['D_HC']=d.D*d.HC
for col in (1,2):
    X=SD if col==2 else []; f=fit(d,'h_test',['D','Aonly_D','HConly_D','A_D_HC','N','A_N']+X,const=False)
    check('4','T4_Heterogeneity_by_Commitment',col,{'D':T(f,'D'),'D x Appointment only':T(f,'Aonly_D'),'D x Commitmen onlyt':T(f,'HConly_D'),'D x Appointment x Commitment':T(f,'A_D_HC'),'(1-D)':T(f,'N'),'(1-D) x Appointment':T(f,'A_N'),'D x A - (1-D) x A':L(f,dict(Aonly_D=1,A_N=-1)),'D x (A and HC - HC)':L(f,dict(A_D_HC=1,HConly_D=-1)),'D x (A and HC - A)':L(f,dict(A_D_HC=1,Aonly_D=-1))},f,'h_test')
    f=fit(d,'h_test',['D','D_A','D_HC','N','A_N']+X,const=False)
    check('D6','AT6_Het_by_Commitment_short',col,{'D':T(f,'D'),'D x Appointment':T(f,'D_A'),'D x Commitment':T(f,'D_HC'),'(1-D)':T(f,'N'),'(1-D) x Appointment':T(f,'A_N'),'D x A - (1-D) x A':L(f,dict(D_A=1,A_N=-1))},f,'h_test')
# Table 6: only by group, no controls
for col,y,X in ((1,'h_test_pos',['A','HC']),(2,'h_test_arv',['A','HC']),(3,'h_test_pos',G),(4,'h_test_arv',G)):
    f=fit(d,y,X); m=dict(zip(('Appointment (A)','Hard Commitment (HC)') if col<3 else ('Appointment only','Hard Commitment only','A and HC'),X)); r={k:T(f,v) for k,v in m.items()}; r['A - HC']=L(f,{X[0]:1,X[1]:-1}); check('6','T6_Positive_ART',col,r,f,y)
# D7
W={'(Proba.  HIV+)':'owninfection100','(Tendency to postpone testing)':'dummy_hivpostpone','(Live for today)':'livefortoday','(ARV life-expectancy gain)':'lifegainarv'}
def prods(vs):
    q=[]
    for v in vs:
        d['zz_'+v]=z(d[v]); q.append('zz_'+v)
        for a in ('A','HC','A_HC'): d[f'{a}x{v}']=d[a]*d['zz_'+v]; q.append(f'{a}x{v}')
    return q
for col in range(1,6):
    vs=[list(W.values())[col-1]] if col<5 else list(W.values())+['age','read','married','testwillingness_score','evertested','timestested','cd_finaldecision']
    f=fit(d,'h_test',G+prods(vs)+X2); r={'Appointment only':T(f,'Aonly'),'Commitment only':T(f,'HConly')}
    for k,v in W.items():
        if v in vs: r['A*'+k]=T(f,'Ax'+v); r['C*'+k]=T(f,'HCx'+v)
    check('D7','AT7_Heterogeneity_by_Other_Xs',col,r,f,'h_test')
# D12
for col,X in ((1,['livefortoday']),(2,['testwillingness_score']),(3,['dummy_hivpostpone']),(4,['livefortoday','testwillingness_score','dummy_hivpostpone'])):
    f=fit(d,'cd_finaldecision',X); nm={'livefortoday':'Lives for Today','testwillingness_score':'Index of Willingness to Get an HIV Test','dummy_hivpostpone':'Tendency to Postpone HIV Testing'}; check('D12','AT12_selfcontrol',col,{**{nm[v]:T(f,v) for v in X},'Constant':T(f,'const')},f,'cd_finaldecision')
R=pd.DataFrame(R); R.to_csv(OUT+'match.csv',index=False); print(R.groupby('table')[['match','within_one_unit']].agg(['sum','count']).to_string()); print(R[~R.match].to_string()); print('all',R.match.sum(),len(R))
# P2
print(d.arm.map(NAMES).value_counts().to_dict(),'control mean',d.h_test[d.arm==0].mean()); a=['age','timestested','totalpartners12','alivechildren','schooling','owninfection100','lifegainarv','expenditures_all','wages']
print('share of whole numbers by group'); print(d.groupby('arm')[a].agg(lambda v:(v%1==0).mean()).round(3).to_string())
print('answers twice:',d[C3+C4+['expenditures_all','wages']].duplicated(keep=False).sum(),'| tests seen',int(d.h_test.sum()),'| dates of tests',d.h_test_date.notna().sum(),'| marked as wrong answers',int((d.h_impostor==1).sum()),'| counted only with them',int((d.h_test_impostor-d.h_test).sum()))
B=[]
for v in C3:
    f=fit(d,v,G); r=np.linalg.solve(f['V'].loc[G,G],f['t'].b[G]); F=f['t'].b[G]@r/3; B.append(dict(answer=v,**{NAMES[i]:d[v][d.arm==i].mean() for i in range(4)},largest_gap_sd=(d.groupby('arm')[v].mean()-d[v][d.arm==0].mean()).abs().max()/d[v].std(),p=stats.f.sf(F,3,f['df'])))
B=pd.DataFrame(B); B.to_csv(OUT+'balance.csv',index=False); print(B.round(3).to_string())
