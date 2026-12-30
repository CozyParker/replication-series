"""P12: the flag for odd classes, rebuilt and tested against the retest."""
from data import *; from ols import *
import warnings; warnings.filterwarnings('ignore')
from scipy import stats
rng=np.random.default_rng(12); c=classes(); a=pupils(); O=[]
def comps(d,e):
    X=d[[f'csf_{e}_{k}' for k in ['class_meanscore','class_std','index_homogeneity','non_response_rate']]].dropna(); Z=(X-X.mean())/X.std(); w,v=np.linalg.eigh(Z.corr().values); i=np.argsort(-w)[:2]; return pd.DataFrame(Z.values@v[:,i],index=X.index)
def km(P,k,starts=20):
    best=None
    for _ in range(starts):
        C=P[rng.choice(len(P),k,False)]
        for _ in range(200):
            l=((P[:,None]-C[None])**2).sum(2).argmin(1); N=np.array([P[l==j].mean(0) if (l==j).any() else C[j] for j in range(k)])
            if np.allclose(N,C): break
            C=N
        s=((P-C[l])**2).sum()
        if best is None or s<best[0]: best=(s,l)
    return best[1]
gap=a[a.matched].groupby('an_schcd')[[f'gap_{s}' for s in SUB]].mean()
for s,e in zip(SUB,['math','telugu','eng']):
    P=comps(c,e); own=c.loc[P.index,s+'_cluster4']; O.append(dict(what='first component, correlation with the file',subject=s,b=abs(np.corrcoef(P[0],c.loc[P.index,s+'_comp1'])[0,1])))
    for k in (4,5,6,7,8):
        l=km(P.values,k); h=c.loc[P.index,f'csf_{e}_index_homogeneity']; j=min(range(k),key=lambda q:h[l==q].mean()); f=pd.Series((l==j)*1.,index=P.index); t=c.loc[P.index,'tabletdata']
        O.append(dict(what=f'{k} groups: flagged, percent',subject=s,paper=100*f[t==0].mean(),tablet=100*f[t==1].mean(),same_as_file=(f==own).mean()))
    d=c.set_index('an_schcd')[[s+'_cluster4','tabletdata','clusterid']].join(gap,how='inner').dropna(subset=['gap_'+s,s+'_cluster4']); p=d[d.tabletdata==0]
    O.append(dict(what='paper schools with a retest: mean gap, flagged / not flagged',subject=s,paper=p[p[s+'_cluster4']==1]['gap_'+s].mean(),tablet=p[p[s+'_cluster4']==0]['gap_'+s].mean(),n=int(p[s+'_cluster4'].sum()),n2=int((1-p[s+'_cluster4']).sum())))
    m=fit(p,'gap_'+s,s+'_cluster4','clusterid')['t'].iloc[1]; O.append(dict(what='difference, flagged minus not',subject=s,b=m.b,lo=m.lo,hi=m.hi,p=m.p))
    big=p['gap_'+s]>10; O.append(dict(what='paper schools overstated by more than 10 points: share flagged',subject=s,b=p[big][s+'_cluster4'].mean(),n=int(big.sum())))
    O.append(dict(what='paper schools not overstated by more than 10 points: share flagged',subject=s,b=p[~big][s+'_cluster4'].mean(),n=int((~big).sum())))
o=pd.DataFrame(O).round(3); o=few(o,o.what.str.contains('share flagged')&(o.b*o.n<4.5),['b']); o.to_csv('../04_outputs/flag.csv',index=False); print(o.to_string())
