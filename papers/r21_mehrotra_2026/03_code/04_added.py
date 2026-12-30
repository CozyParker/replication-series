"""Looks added after the results were seen."""
from data import *
exec(open('03_theory.py').read().split("Y='r2_g1_sent'")[0].split('from data import *')[1])
ID='r2_player2_ID'; Y='r2_g1_sent'; k=np.sort(S[ID].unique()); s0=S.groupby(ID).f2.first().sort_index().values; g=np.searchsorted(k,S[ID]); D=9999; rng=np.random.default_rng(4)
M=np.column_stack([np.ones(472)]+[(S[f].values==v)*1. for f in ('village_ID','enumerator_ID') for v in np.unique(S[f])[1:]]); Q,r_=np.linalg.qr(M); Q=np.linalg.qr(M[:,abs(np.diag(r_))>1e-9])[0]; f=lambda v:v-Q@(Q.T@v)
G=f(np.eye(44)[g]); GG=G.T@G; P=np.array([rng.permutation(s0) for _ in range(D)]); den=np.einsum('ij,jk,ik->i',P,GG,P)
def pv(y): u=G.T@f(y); b0=s0@u/(s0@GG@s0); B=P@u/den; return b0,(1+(abs(B)>=abs(b0)-1e-12).sum())/(D+1)
# A1 people who later drew a woman had already sent less
for c in ('r1_g1_sent','r1_g2_sent'): b,p=pv(S[c].values); out('A1',c+', new lots over names',coef=b,p=p)
# A2 joint balance by new lots (weights as a plain least squares F)
TT=['r1_g1_sent','r1_g2_sent']+COV; s=S.assign(survey_trust=S.survey_trust.fillna(S.survey_trust.mean())); X=np.column_stack([f(s[c].values) for c in TT]); X/=X.std(0); U,_,_=np.linalg.svd(X,full_matrices=False)
def R2(v): z=f(v[g]); return ((U.T@z)**2).sum()/(z@z)
o=R2(s0); out('A2','joint balance of 19 traits, new lots over names',coef=o,p=(1+sum(R2(q)>=o-1e-12 for q in P))/(D+1))
def R2i(z): z=f(z); return ((U.T@z)**2).sum()/(z@z)
out('A2','joint balance, new lots over senders',p=(1+sum(R2i(rng.permutation(S.f2.values))>=o-1e-12 for _ in range(D)))/(D+1))
# A3 same with round 1 amounts held equal
for cv in (['r1_g1_sent'],['r1_g1_sent','r1_g2_sent']): out('A3','headline, held equal: '+' and '.join(cv),fit(S,Y,'f2',cv),'f2')
out('A3','same, errors by receiver',fit(S,Y,'f2',['r1_g1_sent'],cl=ID),'f2')
# A4 each sender against himself: pooled with a dummy for each sender
L['w'],L['r0']=L.player2_gender,L.roundID-1; L['wr0']=L.w*L.r0; m=fit(L,'g1_sent',['w','r0','wr0'],fe=('player1_ID',),cl='player1_ID',nested=471)
for x in ('w','wr0'): out('A4','sender against himself: '+x,m,x)
# A5 are the draws of the two rounds linked?
out('A5','sex drawn in round 1 on sex drawn in round 2',fit(S,'f1','f2'),'f2'); out('A5','headline with sex of round 1 held equal',fit(S,Y,'f2',['f1']),'f2')
# A6 share returned rests on 44 receivers
for y in ('r1_g1_returnshare','r2_g1_returnshare'): kk=y[:2]; out('A6',y+', errors by receiver',fit(S,y,'f1' if kk=='r1' else 'f2',cl=kk+'_player2_ID'),'f1' if kk=='r1' else 'f2')
# A7 giving held equal in Table 6
out('A7','Table 6 col 3 plus round 1 amount',fit(S,Y,'f2',['r2_g2_sent','r1_g1_sent']),'f2')
# A8 is the effect on trust clearly larger than on giving?
S['tg']=S[Y]-S.r2_g2_sent; out('A8','trust minus giving',fit(S,'tg','f2'),'f2')
# A9 real share returned minus expected share
S['ae']=S.r2_g1_returnshare-S.r2_g1_share_expected
for c_,n_ in ((None,'errors by sender'),(ID,'errors by receiver')): out('A9','real minus expected share, '+n_,fit(S,'ae','f2',cl=c_),'f2')
for w,n_ in ((1,'women'),(0,'men')): q=S[(S.f2==w)&S.ae.notna()]; out('A9','averages, '+n_+' as receivers: expected / real',coef=q.r2_g1_share_expected.mean(),se=q.r2_g1_returnshare.mean(),n=len(q))
# A10 round 1 amount held equal, for the other main statements
out('A10','amount among those who sent, round 1 amount held equal',fit(S[S[Y]>0],Y,'f2',['r1_g1_sent']),'f2'); out('A10','women as senders, round 1 amount held equal',fit(S[S.player1_gender==1],Y,'f2',['r1_g1_sent']),'f2')
out('A10','men as senders, round 1 amount held equal',fit(S[S.player1_gender==0],Y,'f2',['r1_g1_sent']),'f2')
S['e2']=S.r1_g1_sent.between(5,25)
for n_,q in (('sent 5 to 25 in round 1',S[S.e2]),('sent 0, 30 or more',S[~S.e2])): out('A11','effect of a woman: '+n_,fit(q,Y,'f2'),'f2')
# A12 rows where sent plus kept is not 50
bad=(S[Y]+S.r2_g1_kept)!=50; print('round 2: rows with sent + kept not 50',int(bad.sum()))
out('A12','headline without rows where sent + kept is not 50',fit(S[~bad],Y,'f2'),'f2'); q=S.copy(); q.loc[bad,Y]=50-q.loc[bad,'r2_g1_kept']; out('A12','headline with 50 minus kept in those rows',fit(q,Y,'f2'),'f2')
# A13 round 3 (Phase II): shares who kept a woman or a man; who was taken from a pair
q=S[S.r3s_choice.notna()]
for w,n_ in ((1,'a woman'),(0,'a man')): z=q[q.r3s_choice_gender2==w].r3s_choice; out('A13','round 3, one name: share who kept '+n_,coef=z.mean(),n=len(z))
q=S[S.r3s_choice.isna()]
for h in (1,0):
    z=q[q.r3j_fh_ml==h]; out('A13',f'round 3, two names: share who took the woman, she had sent back {"more" if h else "less"}',coef=z.r3j_choice_female.mean(),n=len(z))
print('receivers used in round 3:',S.r3s_p2_sID.nunique(),S.r3j_fp2_sID.nunique(),S.r3j_mp2_sID.nunique())
pd.DataFrame(O).round(5).to_csv(OUT+'added.csv',index=False)
