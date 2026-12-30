"""P2 to P13. The kind of test is the one that was given."""
from data import *; from ols import *
from scipy import stats
import warnings; warnings.filterwarnings("ignore")
rng=np.random.default_rng(20261230); a=pupils(); sch=info(); O=[]
def out(chk,what,**k): O.append(dict(check=chk,what=what,**{i:(round(float(v),4) if isinstance(v,(int,float,np.floating,np.integer)) and v is not None else v) for i,v in k.items()}))
def reg(p,what,d,y,X='paper',cl='clusterid',fe=None,key='paper'):
    m=fit(d,y,X,cl,fe); t=m['t'].loc[key]; out(p,what,b=t.b,se=t.se,p=t.p,lo=t.lo,hi=t.hi,n=m['n'],groups=m['G']); return m
G=a[a.matched]
# P2
ss=raw('retest_sample',['an_schcd','Sample']); ss['an_schcd']=ss.an_schcd.astype(float); z=sch.merge(ss,on='an_schcd',how='left')
r0=low(raw('ap_retest_pooled',['StudentID','an_schcd','Class','Tablet_a'])); r0=r0[r0['class']==4]; r0['id']=pd.to_numeric(r0.studentid,errors='coerce')
out('P2','retest rows Class 4',n=len(r0)); out('P2','retest rows without a pupil id',n=r0.id.isna().sum()); out('P2','repeated ids dropped',n=r0.id.dropna().duplicated().sum())
for k,v in ((1,'tablet'),(0,'paper')):
    w=r0[r0.tablet_a==k]; S=z[(z.Sample==1)&(z.Tablet_a==k)].an_schcd; off=a[a.an_schcd.isin(S)]
    out('P2',f'{v}: schools drawn for a retest',n=len(S)); out('P2',f'{v}: schools in the retest file',n=w.an_schcd.nunique()); out('P2',f'{v}: share of retest rows without id',b=w.id.isna().mean(),n=len(w))
    out('P2',f'{v}: pupils with official test in drawn schools',n=len(off)); out('P2',f'{v}: share of them matched to the retest',b=off.matched.mean(),n=len(off)); out('P2',f'{v}: official maths score, matched minus not',b=off[off.matched].math_per_common.mean()-off[~off.matched].math_per_common.mean(),n=len(off))
    out('P2',f'{v}: schools with matched pupils',n=G[G.paper==1-k].an_schcd.nunique())
S=z[z.Sample==1].an_schcd; reg('P2','share matched, paper minus tablet',a[a.an_schcd.isin(S)].assign(m=lambda x:x.matched*1.),'m')
# main, P4
for s in SUB:
    g=G.dropna(subset=['gap_'+s]).copy(); reg('main',s,g,'gap_'+s); reg('main',s+', within blocks',g,'gap_'+s,fe='MandalName')
    g['lot']=1-g.tablet.astype(float); reg('P4',s+': by the lot',g,'gap_'+s,'lot',key='lot'); f=reg('P4',s+': lot moves kind of test',g,'paper','lot',key='lot')
    y=fit(g,'gap_'+s,'lot','clusterid')['t'].loc['lot']; out('P4',s+': lot as instrument (ratio)',b=y.b/f['t'].b['lot'])
    reg('P4',s+': without schools whose test differs from the lot',g[g.lot==g.paper],'gap_'+s)
# P5
z=z.merge(raw('pkm_data').assign(an_schcd=lambda x:x.an_schcd.astype(float)),on='an_schcd'); num=lambda x:pd.to_numeric(x,errors='coerce')
k=z.Schoolmanagement.replace('',np.nan).rank(method='dense')
B=pd.DataFrame(dict(c4=z.Class4_total,prim=z.Primary_total,priv=k.isin([10,11])*1.,rural=(z.Area=='Rural')*1.,eng=(z.Medium=='English')*1.,rooms=num(z.CLROOMS),toil=num(z.TOILETB)+num(z.TOILET_G),elec=(num(z.ELECTRIC_YN)==1)*1.,hm=(num(z.HMROOM_YN)==1)*1.,play=(num(z.PGROUND_YN)==1)*1.,wall=(num(z.BNDRYWALL)==5)*1.,brc=num(z.VISITSBRC),crc=num(z.VISITSCRC))).astype(float)
z['T']=z.Tablet_a.astype(float); q=pd.concat([z[['T','clustid','Sample','an_schcd','MandalName','Cluster','Tablet']],B],axis=1).dropna(subset=list(B)); 
m=fit(q,'T',list(B),'clustid'); v=m['V'].loc[list(B),list(B)]; b=m['t'].b[list(B)].values; F=b@np.linalg.solve(v,b)/len(b); out('P5','joint test of 13 school traits',b=F,p=stats.f.sf(F,len(b),m['G']-1),n=m['n'])
sc=G.groupby('an_schcd').agg({**{f'retest_{s}_per_common':'mean' for s in SUB},**{f'gap_{s}':'mean' for s in SUB},'paper':'first','clusterid':'first','private':'first'}).reset_index()
for s in SUB:
    reg('P5',s+': retest score, paper minus tablet, pupils',G,f'retest_{s}_per_common'); reg('P5',s+': retest score, paper minus tablet, schools',sc,f'retest_{s}_per_common')
    reg('P7',s+': schools with equal weight',sc,'gap_'+s); reg('P7',s+': official score with the retest score held equal',G,f'{s}_per_common',['paper',f'retest_{s}_per_common'])
# P3 lot again: clusters within blocks, with the author's numbers per block and the village rule left out
C=z[z.clustid.notna()].groupby('clustid').agg(M=('MandalName','first'),T=('Tablet','first')).reset_index(); nT=C.groupby('M')['T'].sum()
key=sch.set_index('an_schcd').clustid; G2=G.assign(cl=G.an_schcd.map(key)); draws={s:[] for s in SUB}
ord_=C.sort_values('M'); Mi=ord_.M.values; ids=ord_.clustid.values; kk=ord_.M.map(nT).values.astype(int)
cs={s:G2.dropna(subset=['gap_'+s]).groupby('cl')['gap_'+s].agg(['sum','size']) for s in SUB}; lot={s:G2.dropna(subset=['gap_'+s]).assign(l=lambda x:1-x.tablet) for s in SUB}
code=pd.factorize(Mi)[0]
for _ in range(9999):
    u=code+rng.random(len(code)); o=np.argsort(u); rk=np.empty(len(o),int); rk[o]=np.arange(len(o)); st=np.searchsorted(code,code); t=(rk-st)<kk; T=dict(zip(ids,t))
    for s in SUB:
        w=cs[s]; pap=~np.array([T[i] for i in w.index])
        draws[s].append(w['sum'][pap].sum()/w['size'][pap].sum()-w['sum'][~pap].sum()/w['size'][~pap].sum() if pap.any() and (~pap).any() else np.nan)
for s in SUB:
    d=np.array(draws[s]); d=d[~np.isnan(d)]; g=lot[s]; ob=g[g.l==1]['gap_'+s].mean()-g[g.l==0]['gap_'+s].mean()
    out('P3',s+': by the lot, share of new lots as far out',b=ob,p=(1+(abs(d)>=abs(ob)).sum())/(1+len(d)),n=len(d),lo=np.quantile(d,.025),hi=np.quantile(d,.975))
# P7 wild cluster bootstrap (null imposed, Rademacher)
for s in SUB:
    g=G.dropna(subset=['gap_'+s]); y=g['gap_'+s].values; x=g.paper.values; cl=pd.factorize(g.clusterid.fillna('?'))[0]; ok=g.clusterid.notna().values; y,x,cl=y[ok],x[ok],pd.factorize(cl[ok])[0]; ng=cl.max()+1
    M=np.column_stack([np.ones(len(x)),x]); I=np.linalg.inv(M.T@M)
    def tstat(Y):
        b=I@(M.T@Y); e=Y-M@b; S=np.zeros((ng,2)); np.add.at(S,cl,M*e[:,None]); return b[1]/np.sqrt((I@(S.T@S)@I)[1,1])
    t0=tstat(y); e0=y-y.mean(); c=0
    for _ in range(9999): c+=abs(tstat(y.mean()+e0*rng.choice([-1,1],ng)[cl]))>=abs(t0)
    out('P7',s+': wild cluster bootstrap',p=(1+c)/10000,groups=ng); out('P7',s+': clusters in the retest, paper',n=pd.Series(cl[x==1]).nunique()); out('P7',s+': clusters in the retest, tablet',n=pd.Series(cl[x==0]).nunique())
# P6 Holm
ps=pd.Series({s:fit(G,'gap_'+s,'paper','clusterid')['t'].p['paper'] for s in SUB}).sort_values(); h=0
for i,(s,p) in enumerate(ps.items()): h=max(h,min(1,p*(3-i))); out('P6',s+': Holm',p=h)
# P8, P9, P10
for s in SUB:
    for v,nm in ((0,'tablet'),(1,'paper')):
        g=G[G.paper==v].assign(one=lambda x:0.0); m=g.dropna(subset=['gap_'+s,'clusterid']); y=m['gap_'+s]; e=y-y.mean(); S=e.groupby(m.clusterid).sum(); k=len(S); se=np.sqrt((S**2).sum()*k/(k-1))/len(y); q=stats.t.ppf(.975,k-1)
        out('P8',f'{s}: {nm} test minus retest',b=y.mean(),se=se,p=2*stats.t.sf(abs(y.mean()/se),k-1),lo=y.mean()-q*se,hi=y.mean()+q*se,n=len(y),groups=k)
    for v,nm in ((0,'government'),(1,'private')): reg('P9',f'{s}: {nm}',G[G.private==v],'gap_'+s)
    g=G.assign(px=G.paper*G.private); reg('P9',s+': private minus government',g,'gap_'+s,['paper','private','px'],key='px')
    g=G.dropna(subset=['gap_'+s]).copy(); cu=g[f'retest_{s}_per_common'].quantile([1/3,2/3]).values; g['third']=np.digitize(g[f'retest_{s}_per_common'],cu,right=True)
    for t in range(3): reg('P10',f'{s}: third {t+1} of the retest score',g[g.third==t],'gap_'+s)
    g['ceil']=100-g[f'retest_{s}_per_common']; g['shr']=np.where(g.ceil>0,g['gap_'+s]/g.ceil.replace(0,np.nan),np.nan)
    for t in range(3): out('P10',f'{s}: third {t+1}, room left below 100 (points)',b=g[g.third==t].ceil.mean(),n=(g.third==t).sum())
    sd=G[G.paper==0][f'retest_{s}_per_common'].std(); m=fit(G,'gap_'+s,'paper','clusterid')['t'].loc['paper']; out('P13',s+': in standard deviations of the retest in tablet schools',b=m.b/sd,lo=m.lo/sd,hi=m.hi/sd); out('P13',s+': smallest gap with 80% power',b=2.8*m.se)
    out('P13',s+': percent above the retest in paper schools',b=100*G[G.paper==1]['gap_'+s].mean()/G[G.paper==1][f'retest_{s}_per_common'].mean())
# P11
it={'math':'mq','telugu':'tq','english':'eq'}
for s in SUB:
    cols=[f'{it[s]}{i}' for i in range(1,43)]; r=raw('ap_retest_pooled'); r=r[r.Class==4]; r['id']=pd.to_numeric(r.StudentID,errors='coerce'); r=r[r.id.notna()].drop_duplicates('id'); 
    for f,nm in (('ap_paper_pooled','paper'),('ap_tablet_pooled','tablet')):
        p=raw(f); p['id']=pd.to_numeric(p.StudentID,errors='coerce'); m=p.merge(r,on='id',suffixes=('_o','_r')); d=[]
        for c in cols:
            if c+'_o' in m and c+'_r' in m:
                w=m[[c+'_o',c+'_r']].dropna().astype(float)
                if len(w)>100: d.append((w[c+'_o']-w[c+'_r']).mean()*100)
        out('P11',f'{s}: {nm}, questions above the retest',b=(np.array(d)>0).sum(),n=len(d),lo=min(d),hi=max(d))
o=pd.DataFrame(O); o.to_csv('../04_outputs/checks.csv',index=False); print(o.to_string())
