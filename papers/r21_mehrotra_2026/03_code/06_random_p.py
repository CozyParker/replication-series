"""P1, second part (run after the audit asked for it): p-values from random draws, Table 3, panels A and B, against the article.
Wild bootstrap: robust t, null imposed, random signs. New lots: the sex is shuffled over the senders, plain t, as in the author's code. 9,999 draws each."""
from data import *
rng=np.random.default_rng(6); D=9999; O=[]
PB={1:['.54','.92','.00','.00','.58','.47'],2:['.02','.03','.00','.00','.36','.34']}; PR={1:['.53','.91','.00','.00','.58','.49'],2:['.02','.02','.00','.00','.35','.35']}
for k in (1,2):
    for c in range(1,7):
        y=[f'r{k}_g1_sent',f'r{k}_g1_returnshare',f'r{k}_g2_sent'][(c-1)//2]; x=f'f{k}'; cv=COV if c%2==0 else []
        d=S[[y,x,'village_ID','enumerator_ID']+cv].dropna(); M=np.column_stack([np.ones(len(d))]+[d[v] for v in cv]+[(d[f]==v)*1. for f in ('village_ID','enumerator_ID') for v in np.unique(d[f])[1:]])
        U,s,_=np.linalg.svd(M/np.maximum(np.abs(M).max(0),1),full_matrices=False); Q=U[:,s>1e-9*s[0]]; r=lambda v:v-Q@(Q.T@v)
        yr=r(d[y].values); xr=r(d[x].values); xx=xr@xr; n=len(d); K=Q.shape[1]+1
        def t(Y,X,rob):
            q=(X*X).sum(0); b=(X*Y).sum(0)/q; e=Y-X*b; return b/(np.sqrt((X*X*e*e).sum(0))/q if rob else np.sqrt((e*e).sum(0)/(n-K)/q))
        ob=t(yr[:,None],xr[:,None],True)[0]; ex=0; op=t(yr[:,None],xr[:,None],False)[0]; ep=0
        for _ in range(9):
            m=1111; W=rng.choice([-1.,1.],size=(n,m)); Yb=r(yr[:,None]*W); ex+=(abs(t(Yb,np.repeat(xr[:,None],m,1),True))>=abs(ob)-1e-12).sum()
            Xp=r(np.column_stack([rng.permutation(d[x].values) for _ in range(m)])); ep+=(abs(t(np.repeat(yr[:,None],m,1),Xp,False))>=abs(op)-1e-12).sum()
        O.append(dict(panel='AB'[k-1],column=c,bootstrap_article=PB[k][c-1],bootstrap_ours=round((1+ex)/(D+1),4),new_lots_article=PR[k][c-1] ,new_lots_ours=round((1+ep)/(D+1),4)))
o=pd.DataFrame(O); o.to_csv(OUT+'random_p.csv',index=False); print(o.to_string())
