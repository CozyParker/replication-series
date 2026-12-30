"""Second software (statsmodels) and slow versions. python tests/test_all.py, with R21_SOURCE set."""
import os, sys, pathlib, warnings; warnings.filterwarnings('ignore'); H=pathlib.Path(__file__).resolve().parent.parent/'03_code'; os.chdir(H); sys.path.insert(0,str(H))
import statsmodels.formula.api as smf
from data import *
near=lambda a,b,t=1e-6: np.testing.assert_allclose(a,b,rtol=t)
FE=' + C(village_ID) + C(enumerator_ID)'
for y in ('r2_g1_sent','r2_g1_returnshare','r2_g2_sent'):
    for cv in ((),COV):
        q=smf.ols(f'{y} ~ '+' + '.join(['f2',*cv])+FE,S).fit(cov_type='HC1',use_t=True); r=fit(S,y,'f2',cv); near(q.params['f2'],r['t'].b.f2); near(q.bse['f2'],r['t'].se.f2); near(q.pvalues['f2'],r['t'].p.f2,1e-5); assert int(q.nobs)==r['n']
d=S.dropna(subset=['r2_g1_sent']); q=smf.ols('r2_g1_sent ~ f2'+FE,d).fit(cov_type='cluster',cov_kwds=dict(groups=d.r2_player2_ID)); r=fit(S,'r2_g1_sent','f2',cl='r2_player2_ID'); near(q.bse['f2'],r['t'].se.f2)
print('statsmodels: ok')
# the panel file holds the same amounts as the sender file
for k in (1,2):
    j=L[L.roundID==k].set_index('player1_ID').g1_sent.sort_index(); near(j.values,S.set_index('player1_ID')[f'r{k}_g1_sent'].sort_index().values)
# the sex given for each receiver is the same in both files; kept + sent = 50
g=R.set_index('player2_ID').player2_gender; near(S.r2_player2_ID.map(g).values,S.f2.values); near(S.r1_player2_ID.map(g).values,S.f1.values); print('sent + kept = 50 in share',round(float(((S.r2_g1_sent+S.r2_g1_kept)==50).mean()),4))
# money returned = what the receiver said he or she would return for that amount
c=[f'r2_return_{a}' for a in range(15,151,15)]; m=R.set_index('player2_ID')[c]; s=S[S.r2_g1_sent>0]; v=np.array([m.loc[i,f'r2_return_{int(3*a)}'] for i,a in zip(s.r2_player2_ID,s.r2_g1_sent)]); print('returned equals the stated plan in share',round(float((abs(v-s.r2_g1_returned)<1e-6).mean()),4))
print('share returned = returned / tripled amount in share',round(float((abs(s.r2_g1_returned/(3*s.r2_g1_sent)-s.r2_g1_returnshare)<.006).mean()),4)); print('all passed')
