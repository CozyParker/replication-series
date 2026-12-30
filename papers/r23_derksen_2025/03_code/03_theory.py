"""Theory: a habit needs no date. Main test as locked, then T1 to T9."""
from data import *
import statsmodels.api as sm
R=[]
def add(t,what,r,n=1232,note=''): R.append(dict(test=t,what=what,coef=r['b'],se=r.get('se'),p=r.get('p'),lo=r.get('lo'),hi=r.get('hi'),n=n,note=note))
def row(f,k): t=f['t'].loc[k]; return dict(b=t.b,se=t.se,p=t.p,lo=t.lo,hi=t.hi)
def run(v,se='HC1',extra=(),y='h_test',S=None):
    S=d if S is None else S; S=S.assign(q=v if not isinstance(v,str) else S[v]); q=['q']
    for g in G: S['q_'+g]=S.q*S[g]; q.append('q_'+g)
    for e in extra:
        S['m_'+e]=z(S[e])
        for g in G: S[f'm_{e}_{g}']=S['m_'+e]*S[g]; q.append(f'm_{e}_{g}')
    return fit(S,y,G+q+X2,se)
H=run('Z'); add('main','product of Z and appointment only',row(H,'q_Aonly')); m=R[0]
verdict='Supported' if m['coef']<0 and m['p']<.05 else 'Contradicted' if m['coef']>0 and m['p']<.05 else 'Not supported'
open(OUT+'verdict.txt','w').write(f"{verdict}: product {m['coef']:.4f}, error {m['se']:.4f}, p {m['p']:.4f}, interval {m['lo']:.4f} to {m['hi']:.4f}\n"); print(open(OUT+'verdict.txt').read())
add('main','product of Z and stake only',row(H,'q_HConly')); add('main','product of Z and both',row(H,'q_A_HC')); add('T9','Z among men without an offer, controls held equal',row(H,'q'))
c=d[d.arm==0]; add('T9','Z among men without an offer, no controls',row(fit(c,'h_test',['Z']),'Z'),len(c))
def groups(cuts,lab):
    S=d.copy(); g=pd.cut(S.timestested,cuts,labels=False); q=[]
    for i in range(len(cuts)-1):
        S[f'g{i}']=(g==i).astype(int)
        for a in G: S[f'g{i}{a}']=S[f'g{i}']*S[a]; q.append(f'g{i}{a}')
    f=fit(S,'h_test',q+[f'g{i}' for i in range(1,len(cuts)-1)]+X2)
    for i,l in enumerate(lab):
        k=S[g==i]; add('T1' if len(cuts)<5 and lab[0]!='never tested' else 'T2',f'effect of appointment: {l}',row(f,f'g{i}Aonly'),len(k),'' if lab[0]=='never tested' else f"no offer {k.h_test[k.arm==0].mean():.3f} ({(k.arm==0).sum()} men), appointment {k.h_test[k.arm==1].mean():.3f} ({(k.arm==1).sum()} men)")
    j=len(cuts)-2; add('T1' if lab[0]!='never tested' else 'T2',f'{lab[-1]} less {lab[0]}',lc(f,{f'g{j}Aonly':1,'g0Aonly':-1}))
groups([-1,3.5,999],['0 to 3 tests','4 or more']); groups([-1,2.5,4.5,999],['0 to 2 tests','3 or 4','5 or more']); groups([-1,.5,999],['never tested','tested before'])
S=d.assign(q=d.Z); S['qA']=S.q*S.A; S['qH']=S.q*S.HC; S['qAH']=S.q*S.A_HC; f=fit(S,'h_test',['A','HC','q','qA','qH']+X2); add('T3','any appointment against none, product',row(f,'qA')); add('T3','money at stake against none, product',row(f,'qH'))
add('T4','plain number cut at 10, for one test more',row(run(d.timestested.clip(upper=10)),'q_Aonly')); add('T4','rank, 0 to 1',row(run(d.timestested.rank(pct=True)),'q_Aonly'))
add('T5','products with age, marriage, willingness and wish for the stake added',row(run('Z',extra=('age','married','testwillingness_score','cd_finaldecision')),'q_Aonly'))
E=np.column_stack([np.ones(len(d)),d[G],d.Z,d[G].mul(d.Z,axis=0)]).astype(float); q=sm.GLM(d.h_test,E,family=sm.families.Poisson()).fit(cov_type='HC1'); b,s=q.params.iloc[5],q.bse.iloc[5]; add('T6','ratio of testing rates, logarithm (Poisson, no controls)',dict(b=b,se=s,p=q.pvalues.iloc[5],lo=b-1.96*s,hi=b+1.96*s))
add('T7','HC3',row(run('Z','HC3'),'q_Aonly'))
rng=np.random.default_rng(20261231); N=9999; X=np.column_stack([np.ones(len(d)),d[X2+['Z']]]).astype(float); X=X[:,prep(X)]; Q,_=np.linalg.qr(X); M=lambda v: v-Q@(Q.T@v); ry=M(d.h_test.values.astype(float)); zz=d.Z.values
def cf(a):
    D=np.column_stack([a==1,a==2,a==3]).astype(float); return np.linalg.lstsq(M(np.column_stack([D,D*zz[:,None]])),ry,rcond=None)[0][3]
b0=cf(d.arm.values); k=sum(abs(cf(rng.permutation(d.arm.values)))>=abs(b0)-1e-12 for _ in range(N)); add('T7','9,999 reorderings of the groups',dict(b=b0,p=(k+1)/(N+1)))
S=d[d.A==1]; add('T8','signed up for an appointment, by Z (all men offered one), controls held equal',row(fit(S,'A_ATET',['Z']+X2),'Z'),len(S)); add('T8','the same, no controls',row(fit(S,'A_ATET',['Z']),'Z'),len(S))
R=pd.DataFrame(R); R.round(5).to_csv(OUT+'theory.csv',index=False); print(R.round(4).to_string())
