"""P1: every number of Tables 1, 2, A1, A2 and D1 against the author's result tables in the package."""
import re
from data import *; from ols import *
OUT=os.environ['R20_SOURCE']+'/Outputs/Tables/'; R=[]
def dec(x): x=re.sub(r'[*(),]','',x); return float(x),len(x.split('.')[1]) if '.' in x else 0
def sig(x):                       # outreg2 prints 4 significant digits at least
    return dec(x)
def add(t,r,c,printed,ours):
    p,k=dec(str(printed)); R.append(dict(table=t,row=r,column=c,printed=p,ours=round(ours,5),match=abs(p-ours)<=.5*10**-k+1e-6))
def txt(f): return [l.rstrip('\n').split('\t') for l in open(OUT+f,errors='ignore')]
def block(t,f,models):
    L=txt(f); get=lambda k:next(i for i,l in enumerate(L) if l[0]==k)
    for lab,name in (('paper','paper'),('Constant','const')):
        i=get(lab)
        for j,m in enumerate(models): add(t,name,j+1,L[i][2+j],m['t'].b[name]); add(t,name+' se',j+1,L[i+1][2+j],m['t'].se[name])
    for lab,k in (('Observations','n'),('R-squared','r2')):
        for j,m in enumerate(models): add(t,k,j+1,L[get(lab)][2+j],m[k])
a=pupils()
block('2A','T2_PanelA.txt',[fit(a,s+'_per_common','paper','clusterid',f) for f in (None,'MandalName') for s in SUB])
block('2B','T2_PanelB.txt',[fit(a,'gap_'+s,'paper','clusterid',f) for f in (None,'MandalName') for s in SUB])
c=classes(); s0=info(); c=c.merge(s0[['an_schcd','MandalName']],on='an_schcd'); c['paper']=1-c.tabletdata
block('2C','T2_PanelC.txt',[fit(c,s+'_cluster4','paper','clusterid',f) for f in (None,'MandalName') for s in SUB])
a['has']=1
M=[]
for f in (None,'MandalName'):
    for s in SUB: M.append(fit(a[a[s+'_per_common'].notna()],'retest_'+s+'_per_common','paper','an_schcd',f))
block('A1','TA1_retest_scores.txt',M)
# Table A2
adm=raw('basic_admin_school_19')[['an_schcd','BLOCK_NAME']].merge(raw('gnl_admin_school_19',['an_schcd','VISITSBRC','VISITSCRC']),on='an_schcd').merge(raw('enrol_data')[['an_schcd']+[x for x in raw('enrol_data').columns if x.lower() in('c4_totb','c4_totg')]],on='an_schcd')
adm.columns=[x.lower() for x in adm]; adm['an_schcd']=adm.an_schcd.astype(float)
for x in ['visitsbrc','visitscrc','c4_totb','c4_totg']: adm[x]=pd.to_numeric(adm[x],errors='coerce')
adm['inspections']=adm.visitsbrc+adm.visitscrc; adm['enrolment_g4']=adm[['c4_totb','c4_totg']].sum(axis=1,min_count=1)
b=a.merge(adm,on='an_schcd',how='left'); b['tabletdata']=1-b.paper; b['block']=b.block_name.replace('',np.nan)
for s in SUB:
    L=txt(f'TA2_heterogeneity_{s}.txt')
    for j,(v,inter) in enumerate([('private','privatetablet'),('enrolment_g4','enrolmenttablet'),('inspections','inspectionstablet')]):
        b[inter]=b[v]*b.tabletdata; m=fit(b,s+'_per',['tabletdata',v,inter],'clusterid','block')
        for lab in ('tabletdata',v,inter,'Constant'):
            i=next(i for i,l in enumerate(L) if l[0]==lab); k='const' if lab=='Constant' else lab
            add('A2 '+s,k,j+1,L[i][2+j],m['t'].b[k]); add('A2 '+s,k+' se',j+1,L[i+1][2+j],m['t'].se[k])
        for lab,k in (('Observations','n'),('R-squared','r2')): add('A2 '+s,k,j+1,next(l for l in L if l[0]==lab)[2+j],m[k])
        u=b[[s+'_per',v,'block','clusterid','an_schcd']].dropna(); u=u[u.groupby('block')[v].transform('size')>1]
        add('A2 '+s,'pupil mean',j+1,next(l for l in L if l[0]=='Student covariate Mean')[2+j],u[v].mean())
        o=b.sort_values(['an_schcd','studentid'],na_position='last'); f1=o.groupby('an_schcd').cumcount()==0; sm=b.groupby('an_schcd')[v].mean()
        o['sm']=np.where(f1,o.an_schcd.map(sm),np.nan); add('A2 '+s,'school mean',j+1,next(l for l in L if l[0]=='School covariate mean')[2+j],o.loc[o.index.isin(u.index),'sm'].mean())
# Table D1 (all schools, also the 11 that the school list does not hold)
c=classes()
for s,e in zip(SUB,['math','telugu','eng']):
    L=[l for l in txt(f'TD1_summary_clusters_{s}.xls') if l and l[0] in list('123456')+['Total']]
    for k in range(7):
        w=c if k==6 else c[c[s+'_cluster']==k+1]
        for j,v in enumerate(['class_meanscore','class_std','index_homogeneity','non_response_rate']): add('D1 '+s,f'type {k+1}' if k<6 else 'all',v,L[k][1+j],c[c[s+'_cluster'].notna()][f'csf_{e}_{v}'].mean() if k==6 else w[f'csf_{e}_{v}'].mean())
        q=c[c[s+'_cluster'].notna()]; w=q if k==6 else q[q[s+'_cluster']==k+1]
        for j,(f) in enumerate([q.tabletdata==0,q.tabletdata==1,q.tabletdata>=0]):
            add('D1 '+s,f'type {k+1}' if k<6 else 'all',f'share {j}',L[7+k][1+2*j],100*(f&q.index.isin(w.index)).sum()/f.sum()); add('D1 '+s,f'type {k+1}' if k<6 else 'all',f'count {j}',L[7+k][2+2*j],(f&q.index.isin(w.index)).sum())
# Table 1
z=info().merge(raw('retest_sample',['an_schcd','Sample']).assign(an_schcd=lambda x:x.an_schcd.astype(float)),on='an_schcd'); p=raw('pkm_data'); p['an_schcd']=p.an_schcd.astype(float); z=z.merge(p,on='an_schcd')
num=lambda x:pd.to_numeric(x,errors='coerce'); k=z.Schoolmanagement.replace('',np.nan).rank(method='dense')
z['private']=k.isin([10,11])*1.; z['govt']=1-z.private; z['rural']=(z.Area=='Rural')*1.; z['eng']=(z.Medium=='English')*1.; z['tel']=1-z.eng
z['rooms']=num(z.CLROOMS); z['toilets']=num(z.TOILETB)+num(z.TOILET_G); z['elec']=(num(z.ELECTRIC_YN)==1)*1.; z['hm']=(num(z.HMROOM_YN)==1)*1.; z['play']=(num(z.PGROUND_YN)==1)*1.; z['nowall']=(num(z.BNDRYWALL)==5)*1.; z['brc']=num(z.VISITSBRC); z['crc']=num(z.VISITSCRC)
V=['Class4_total','Primary_total','govt','private','rural','eng','tel','rooms','toilets','elec','hm','play','nowall','brc','crc']; z[V]=z[V].astype(float)
X=pd.read_excel(OUT+'T1_Balancetable_Sampling.xlsx',header=None)
for j,(T,w) in enumerate([('Tablet',z),('Tablet_a',z),('Tablet_a',z[z.Sample==1])]):
    for i,v in enumerate(V):
        m=fit(w.assign(T=w[T].astype(float)),v,'T','clustid'); q=X.iloc[3+i,1+4*j:5+4*j].astype(str).tolist()
        for n,pv,o in zip(['tablet','paper','diff','diff se'],q,[w[w[T]==1][v].mean(),w[w[T]==0][v].mean(),m['t'].b['T'],m['t'].se['T']]): add('1',v,f'{n} {j+1}',pv,o)
    for n,pv,o in zip(['tablet','paper','all'],X.iloc[18,1+4*j:4+4*j].astype(str),[(w[T]==1).sum(),(w[T]==0).sum(),len(w)]): add('1','schools',f'{n} {j+1}',pv,o)
r=pd.DataFrame(R); r.to_csv('../04_outputs/match.csv',index=False); print(r.groupby('table').match.agg(['sum','size'])); print(r.match.sum(),len(r)); print(r[~r.match].to_string())
