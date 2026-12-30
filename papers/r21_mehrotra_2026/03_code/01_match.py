"""P1: every printed number of Tables 1, 3, 4, 5, 6 and 7 that we read."""
from data import *
from scipy.optimize import minimize
O=[]
def add(t,r,c,p,o):
    p=str(p); k=len(p.split('.')[1]) if '.' in p else 0; O.append(dict(table=t,row=r,column=c,printed=float(p),ours=round(o,5),match=abs(float(p)-o)<=.5*10**-k+1e-6))
def col(t,c,m,rows,n=None,r2=None,mean=None):
    for x,(b,s) in rows.items(): add(t,x,c,b,m['t'].b[x]); add(t,x+' se',c,s,m['t'].se[x])
    if n: add(t,'n',c,n,m['n'])
    if r2: add(t,'r2',c,r2,m['r2'])
    if mean: add(t,'mean',c,mean,m['mean'])
# Table 1
D=S.assign(w=S.player1_gender)
def cell(g,k,ws,fs): v=f'r{k}_{g}_sent'; d=D[D.w.isin(ws)&D[f'f{k}'].isin(fs)][v]; return d
T1={'g1':[('all',(0,1),(0,1),'472 9.58 9.36 472 8.78 9.27 0.19'),('ff',(1,),(1,),'121 9.17 8.67 119 7.61 6.95 0.12'),('mf',(0,),(1,),'118 10.21 8.85 116 7.80 7.73 0.03'),('both-f',(0,1),(1,),'239 9.69 8.76 235 7.70 7.32 0.00'),('fm',(1,),(0,),'118 9.66 9.38 120 10 10.89 0.80'),('mm',(0,),(0,),'115 9.26 10.56 117 9.70 10.69 0.75'),('both-m',(0,1),(0,),'233 9.46 9.96 237 9.85 10.77 0.68')],
'g2':[('all',(0,1),(0,1),'472 4.82 7.01 472 4.38 7.17 0.34'),('ff',(1,),(1,),'121 4.38 6.97 119 3.53 5.50 0.30'),('mf',(0,),(1,),'118 4.87 5.93 116 4.48 6.99 0.65'),('both-f',(0,1),(1,),'239 4.62 6.47 235 4.00 3.19 0.29'),('fm',(1,),(0,),'118 4.15 5.96 120 4.21 7.48 0.95'),('mm',(0,),(0,),'115 5.91 8.80 117 5.30 8.39 0.59'),('both-m',(0,1),(0,),'233 5.02 7.53 237 4.75 7.94 0.70')]}
for g,Q in T1.items():
    for nm,w,f,v in Q:
        v=v.split(); a,b=cell(g,1,w,f),cell(g,2,w,f); o=[len(a),a.mean(),a.std(),len(b),b.mean(),b.std(),stats.ttest_ind(a,b,equal_var=False).pvalue]
        for k,p,x in zip(['n1','mean1','sd1','n2','mean2','sd2','p'],v,o): add('1',f'{g} {nm}',k,p,x)
# Table 3
P3={1:[((.51,.84),472,.07,9.58),((.10,.87),471,.11,9.54),(('-.10','.02'),357,.09,.45),(('-.09','.03'),356,.13,.45),(('-.34','.61'),472,.11,4.82),(('-.44','.65'),471,.14,4.79)],2:[(('-1.90','.83'),472,.09,8.78),(('-1.91','.87'),471,.11,8.72),(('-.08','.02'),335,.07,.40),(('-.08','.02'),334,.11,.40),(('-.60','.63'),472,.09,4.38),(('-.60','.64'),471,.14,4.34)]}
fx=lambda v: v if isinstance(v,str) else f'{v:.2f}'
for k,Q in P3.items():
    for c,(bs,n,r2,mn) in enumerate(Q,1):
        y=[f'r{k}_g1_sent',f'r{k}_g1_returnshare',f'r{k}_g2_sent'][(c-1)//2]; col('3'+'AB'[k-1],c,fit(S,y,f'f{k}',COV if c%2==0 else ()),{f'f{k}':(fx(bs[0]),fx(bs[1]))},n,fx(r2),fx(mn))
L['w'],L['r'],L['wr']=L.player2_gender,L.roundID,L.salient_player2gender
PC=[('3.06 1.87 .46 .93 -2.52 1.18',944,'.07','9.18'),('2.47 1.87 .29 .92 -2.23 1.18',942,'.11','9.13'),('-.13 .05 -.07 .03 .03 .03',692,'.08','.42'),('-.13 .05 -.07 .03 .03 .03',690,'.10','.42'),('-.02 1.39 -.29 .68 -.31 .89',944,'.09','4.60'),('-.13 1.39 -.33 .70 .24 .88',942,'.13','4.57')]
for c,(v,n,r2,mn) in enumerate(PC,1): v=v.split(); y=['g1_sent','g1_returnshare','g2_sent'][(c-1)//2]; col('3C',c,fit(L,y,['w','r','wr'],COV if c%2==0 else ()),{x:(v[2*i],v[2*i+1]) for i,x in enumerate(['w','r','wr'])},n,r2,mn)
# Table 4
d=S[S.r3s_choice.notna()].copy(); d['f'],d['h'],d['fs']=d.r3s_choice_gender2,d.r3s_r1perform,d.player1_gender; d['f_fs'],d['h_fs']=d.f*d.fs,d.h*d.fs; C2=[c for c in COV if c!='player1_gender']
def Ft(m,ix): b=m['t'].b.iloc[ix].values; V=m['V'][np.ix_([i+1 for i in ix],[i+1 for i in ix])]; return stats.f.sf(b@np.linalg.solve(V,b)/len(ix),len(ix),m['df'])
def eq(m,i,j): b=m['t'].b; V=m['V']; return 2*stats.t.sf(abs((b.iloc[i]-b.iloc[j])/np.sqrt(V[i+1,i+1]+V[j+1,j+1]-2*V[i+1,j+1])),m['df'])
for c,X,cv,rows,n,r2,pj in [(1,['f','h'],(),'.14 .05 .10 .06',235,'.13','.01'),(2,['f','h'],COV,'.12 .06 .11 .06',234,'.20','.03'),(3,['f','h','f_fs','h_fs','fs'],(),'.02 .08 -.02 .08 .24 .11 .26 .11 -.19 .11',235,'.18','.00'),(4,['f','h','f_fs','h_fs','fs'],C2,'.03 .08 -.01 .08 .19 .12 .25 .11 -.15 .12',234,'.23','.01')]:
    v=rows.split(); m=fit(d,'r3s_choice',X,cv); col('4',c,m,{x:(v[2*i],v[2*i+1]) for i,x in enumerate(X)},n,r2,'.77'); add('4','joint p',c,pj,Ft(m,[0,1] if c<3 else [0,1,2,3]))
    if c<3: add('4','high = female p',c,['.63','.91'][c-1],eq(m,0,1))
# Table 5
d=S[S.r3s_choice.isna()].copy(); d['h']=d.r3j_fh_ml; d['fs']=d.player1_gender; d['h_fs']=d.h*d.fs
A='.29 .07 .12|.29 .07 .23|-.26 .06 .13|-.26 .06 .22|-.03 .05 .09|-.03 .05 .15'.split('|'); Bp='.17 .10 .12 .10 .21 .13 .18|.18 .10 .13 .10 .21 .13 .24|-.20 .09 -.15 .10 -.10 .11 .18|-.19 .10 -.16 .10 -.11 .13 .22|.03 .07 .03 .06 -.11 .09 .10|.02 .07 .03 .07 -.10 .09 .15'.split('|'); M=['.56','.31','.13']
for c in range(1,7):
    y=['r3j_choice_female','r3j_choice_male','r3j_choice_anon'][(c-1)//2]; v=A[c-1].split(); col('5A',c,fit(d,y,'h',COV if c%2==0 else ()),{'h':v[:2]},237,v[2]); v=Bp[c-1].split(); col('5B',c,fit(d,y,['h','fs','h_fs'],C2 if c%2==0 else ()),{x:(v[2*i],v[2*i+1]) for i,x in enumerate(['h','fs','h_fs'])},237,v[6],M[(c-1)//2])
# Table 6
for c,(k,v,n,r2,mn) in enumerate([(1,'.73 .75 .65 .06',472,'.28','9.58'),(1,'.38 .77 .63 .06',471,'.30','9.54'),(2,'-1.49 .71 .70 .06',472,'.35','8.78'),(2,'-1.50 .75 .69 .05',471,'.36','8.72')],1): v=v.split(); col('6',c,fit(S,f'r{k}_g1_sent',[f'f{k}',f'r{k}_g2_sent'],COV if c%2==0 else ()),{f'f{k}':v[:2],f'r{k}_g2_sent':v[2:]},n,r2,mn)
for c,(v,n,r2,mn) in enumerate([('3.04 1.65 .67 .04 .66 .82 -2.31 1.03',944,'.31','9.18'),('2.56 1.66 .65 .04 .50 .82 -2.07 1.03',942,'.32','9.13')],5): v=v.split(); col('6',c,fit(L,'g1_sent',['w','g2_sent','r','wr'],COV if c==6 else ()),{x:(v[2*i],v[2*i+1]) for i,x in enumerate(['w','g2_sent','r','wr'])},n,r2,mn)
# Table 7: tobit with an upper limit of 50, robust standard errors as in Stata (score sandwich, n/(n-1))
def tobit(d,y,x,cov=()):
    m=d[[y,x,'village_ID','enumerator_ID',*cov]].dropna(); C=[np.ones(len(m)),m[x].values]+[m[c].values for c in cov]+[(m[f].values==k)*1. for f in ('village_ID','enumerator_ID') for k in np.unique(m[f])[1:]]
    A=[]
    for c in C:
        if not A or np.linalg.matrix_rank(np.column_stack(A+[c/np.abs(c).max()]))>len(A): A.append(c/np.abs(c).max())
    M=np.column_stack(A); s0=np.abs(m[x]).max(); Y=m[y].values; cen=Y>=50; n,k=M.shape
    def parts(t):
        b,s=t[:k],np.exp(t[k]); z=(Y-M@b)/s; h=stats.norm.pdf(z)/np.maximum(stats.norm.sf(z),1e-300); sf=stats.norm.logsf(z)
        ll=np.where(cen,sf,stats.norm.logpdf(z)-t[k]); gz=np.where(cen,-h,-z)          # d ll / d z
        S=np.column_stack([M*(-gz/s)[:,None],np.where(cen,h*z,z*z-1)]); return ll,S
    b0=np.linalg.lstsq(M,Y,rcond=None)[0]; t=np.r_[b0,np.log((Y-M@b0).std())]
    def hess(t):
        H=np.zeros((k+1,k+1)); 
        for j in range(k+1): e=np.zeros(k+1); e[j]=1e-5; H[j]=(parts(t+e)[1].sum(0)-parts(t-e)[1].sum(0))/2e-5
        return (H+H.T)/2
    for _ in range(50):
        g=parts(t)[1].sum(0); st=np.linalg.solve(hess(t),g); t=t-st
        if abs(st).max()<1e-9: break
    Hi=np.linalg.inv(hess(t)); S=parts(t)[1]; V=Hi@(S.T@S)@Hi*n/(n-1)
    t0=np.r_[Y.mean(),np.log(Y.std())]
    def l0(q): z=(Y-q[0])/np.exp(q[1]); return -np.where(cen,stats.norm.logsf(z),stats.norm.logpdf(z)-q[1]).sum()
    r=minimize(l0,t0,method='Nelder-Mead',options=dict(xatol=1e-8,fatol=1e-8)); return t[1]/s0,np.sqrt(V[1,1])/s0,n,1-parts(t)[0].sum()/-r.fun
T7={1:['.50 .82 472 .01','.08 .84 471 .02','-.34 .60 472 .02','-.45 .62 471 .02'],2:['-1.91 .82 472 .01','-1.92 .84 471 .02','-.60 .62 472 .02','-.60 .62 471 .02']}
for k,Q in T7.items():
    for c,v in enumerate(Q,1):
        o=tobit(S,f'r{k}_g{(c+1)//2}_sent',f'f{k}',COV if c%2==0 else ())
        for r,p,x in zip(['b','se','n','pseudo r2'],v.split(),o): add('7'+'AB'[k-1],r,c,p,x)
r=pd.DataFrame(O); r['unit']=[10.0**-(len(str(p).split('.')[1]) if '.' in str(p) and p%1 else 0) for p in r.printed]; r['within_one_unit']=[m or abs(p-o)<=.01+1e-9 for m,p,o in zip(r.match,r.printed,r.ours)]; r=r.drop(columns='unit'); r.to_csv(OUT+'match.csv',index=False); print(r.groupby('table').match.agg(['sum','size'])); print(r.match.sum(),r.within_one_unit.sum(),len(r)); print(r[~r.match&~r.within_one_unit].to_string())
