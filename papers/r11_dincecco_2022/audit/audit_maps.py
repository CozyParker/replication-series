"""Attack on P5: other null maps. Battles placed at random, same formula as the paper; Gaussian maps with the real map's distribution."""
import sys,numpy as np,pandas as pd
from scipy import stats
d=pd.read_stata(sys.argv[1]+'/conflictexposure.dta',convert_categoricals=False)
d=d[~d.district_gadm.isin(['Nicobar Islands','South Andaman','North and Middle Andaman','Lakshadweep'])]
G='latitude_gadm longitude_gadm altit nprug precip ramank dryrice wrice wheat kmal'.split();X='Land_250_1757';P='lnpdgpd1990';S='state_gadm'
d=d.dropna(subset=['lnlights_001',X,P]+G).reset_index(drop=True);n=len(d)
W=np.column_stack([np.ones(n)]+[(d[x]-d[x].mean())/d[x].std() for x in [P]+G]+[(d[S]==s).astype(float) for s in sorted(d[S].unique())[1:]]);Q=np.linalg.qr(W)[0];K=W.shape[1]+1
M=lambda v:v-Q@(Q.T@v);y=M(d.lnlights_001.to_numpy());g=pd.get_dummies(d[S]).to_numpy(float);L=g.shape[1]
def T(F):
    F=M(F);s=(F**2).sum(0);b=y@F/s;E=F*(y[:,None]-F*b);return abs(b)/np.sqrt((E**2).sum(0)/s**2*n/(n-K)),abs(b)/np.sqrt(((g.T@E)**2).sum(0)/s**2*L/(L-1)*(n-1)/(n-K)),b
la,lo=np.radians(d.latitude_gadm.to_numpy()),np.radians(d.longitude_gadm.to_numpy())
def D(a,o): h=np.sin((la[:,None]-a)/2)**2+np.cos(la[:,None])*np.cos(a)*np.sin((lo[:,None]-o)/2)**2;return 12742*np.arcsin(np.sqrt(np.clip(h,0,1)))
t0,c0,b0=[v[0] for v in T(d[[X]].to_numpy())];rng=np.random.default_rng(2026)
def rep(l,F):
    F=F[:,F.std(0)>0];t,c,b=T(F);print(f'{l:58s} robust: >1.96 {np.mean(t>1.96):.3f} >=real {np.mean(t>=t0):.4f} | clustered: >2.03 {np.mean(c>2.035):.3f} >=real {np.mean(c>=c0):.3f} | |b|>=real {np.mean(abs(b)>=b0):.3f} maps {F.shape[1]}')
print('real t',t0,'clustered t',c0)
DD=D(la,lo);z=np.sort(d[X].to_numpy());R=2000
for r in (100,303,600):
    F=np.linalg.cholesky(np.exp(-DD/r)+1e-8*np.eye(n))@rng.standard_normal((n,R));rep(f'Gaussian, range {r} km',F)
    rep(f'Same ranks, real distribution, range {r} km',z[F.argsort(0).argsort(0)])
# battles at random: near a random district centroid (+-0.5 degree), n battles; clustered version: parents + offspring
def expo(a,o): x=D(a,o);return np.where(x<=250,1/(1+x),0).sum(1)
for nb in (60,100,150):
    F=np.empty((n,R));H=np.empty((n,R))
    for i in range(R):
        k=rng.integers(0,n,nb);F[:,i]=expo(la[k]+np.radians(rng.uniform(-.5,.5,nb)),lo[k]+np.radians(rng.uniform(-.5,.5,nb)))
        k=rng.choice(rng.integers(0,n,12),nb);H[:,i]=expo(la[k]+np.radians(rng.normal(0,1.5,nb)),lo[k]+np.radians(rng.normal(0,1.5,nb)))
    rep(f'{nb} battles at random places',F);rep(f'{nb} battles in 12 random clusters',H)
