"""Theory: a label moves the undecided. Tests T1 to T9 of 07_theory_plan.md."""
from data import *
O=[]
def out(ck,what,m=None,x=None,**k):
    r=dict(test=ck,what=what)
    if m is not None: t=m['t'].loc[x]; r.update(coef=t.b,se=t.se,p=t.p,lo=t.lo,hi=t.hi,n=m['n'])
    r.update(k); O.append(r); print({a:(round(float(b),4) if isinstance(b,(float,np.floating)) else b) for a,b in r.items()})
Y='r2_g1_sent'; X='r1_g1_share_expected'; A=S[S[X].notna()].copy(); S['e2']=S.r1_g1_sent.between(5,25)*1.
def T(d,lo,hi,y=Y,cov=(),edge=None):
    d=d.copy(); d['e']=d[X].between(lo,hi)*1. if edge is None else d[edge]; d['fe']=d.f2*d.e; return fit(d,y,['fe','f2','e'],cov),d
m,d=T(A,.23,.43); print('edge n',int(d.e.sum()),len(d)); out('T1','woman x edge (expected share 0.23 to 0.43)',m,'fe',smallest=2.8*m['t'].se.fe); b1=m['t'].b.fe
m2,_=T(S,0,0,edge='e2'); out('T2','woman x edge (sent 5 to 25)',m2,'fe')
sx=A.groupby('r2_player2_ID').f2.first(); full=S.groupby('r2_player2_ID').f2.first(); k=full.index; rng=np.random.default_rng(15); s0=full.values; g=d.r2_player2_ID.map({a:i for i,a in enumerate(k)}).values
M=np.column_stack([np.ones(len(d)),d.e]+[(d[f].values==v)*1. for f in ('village_ID','enumerator_ID') for v in np.unique(d[f])[1:]]); Q,_r=np.linalg.qr(M); Q=np.linalg.qr(M[:,abs(np.diag(_r))>1e-9])[0]; f=lambda v:v-Q@(Q.T@v); G=np.eye(44)[g]; G1,G2,y=f(G),f(G*d.e.values[:,None]),f(d[Y].values)
def bb(s): return np.linalg.lstsq(np.column_stack([G1@s,G2@s]),y,rcond=None)[0][1]
assert abs(bb(s0)-b1)<1e-8; B=np.array([bb(rng.permutation(s0)) for _ in range(9999)]); out('T3','T1, new lots over 44 names',p=(1+(abs(B)>=abs(b1)).sum())/10000)
d['r1c']=d.r1_g1_sent-d.r1_g1_sent.mean(); d['fr1']=d.f2*d.r1c; out('T4','T1, round 1 amount and its product held equal',fit(d,Y,['fe','f2','e'],['r1c','fr1']),'fe')
for nm,s in [('edge',d[d.e==1]),('not edge, sent something',d[d.e==0]),('expect less than edge',d[d[X]<.23]),('expect more than edge',d[d[X]>.43]),('sent nothing in round 1',S[S.r1_g1_sent==0]),('third 1: under 0.43',A[A[X]<.43]),('third 2: 0.43 to 0.60',A[A[X].between(.43,.6)]),('third 3: over 0.60',A[A[X]>.6])]:
    if len(s)<30: out('T5',nm,n=len(s)); continue
    out('T5','effect of a woman: '+nm,fit(s,Y,'f2'),'f2')
out('T6','edge 0.13 to 0.53',T(A,.13,.53)[0],'fe'); out('T6','edge one third exactly',T(A,1/3-.002,1/3+.002)[0],'fe')
out('T7','T1 in the game of giving',T(A,.23,.43,'r2_g2_sent')[0],'fe')
A['chg']=(A[Y]!=A.r1_g1_sent)*1.; out('T8','any change between the rounds, by edge',T(A,.23,.43,'chg')[0],'e')
for w,n_ in ((1,'women'),(0,'men')): out('T9','T1, '+n_+' as senders',T(A[A.player1_gender==w],.23,.43)[0],'fe')
t1=O[0]; t2=O[1]
v='Supported' if t1['coef']<0 and t1['p']<.05 and t2['coef']<0 else 'Mixed' if (t1['coef']<0 and t1['p']<.05) or (t1['p']>=.05 and t2['coef']<0 and t2['p']<.05) else 'Contradicted' if t1['coef']>0 and t1['p']<.05 else 'Not supported'
print('VERDICT',v); pd.DataFrame(O).round(5).to_csv(OUT+'theory.csv',index=False); open(OUT+'verdict.txt','w').write(v+'\n')
