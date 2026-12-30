"""05_comparison.csv and site_estimates.csv."""
from data import *
m=pd.read_csv(OUT+'match.csv'); H=fit(S,'r2_g1_sent','f2')['t'].iloc[0]; Q='article read through a web tool'
rows=[dict(spec='Headline',outcome='rupees sent in the trust game, round 2, woman against man',paper_coef=-1.90,paper_se=.83,paper_n=472,my_coef=round(H.b,4),my_se=round(H.se,4),my_n=472,sign_match=True,sig_match=True,ratio=round(H.b/-1.9,3),grade='Exact',table_ref='Table 3, panel B, column 1',note=Q)]
for _,r in m.iterrows(): rows.append(dict(spec='P1',outcome=f'{r.row}, column {r.column}',paper_coef=r.printed,my_coef=r.ours,sign_match=r.printed*r.ours>=0 or abs(r.ours)<.005,ratio=round(r.ours/r.printed,3) if r.printed else '',grade='Exact' if r.match else 'Within one unit of the last digit' if r.within_one_unit else 'Different',table_ref='Table '+str(r.table),note='judged at the printed digits; '+Q))
pd.DataFrame(rows).astype(dict(paper_n='Int64',my_n='Int64')).to_csv('../05_comparison.csv',index=False)
E_=[]
def a(c,y,x,cv=(),d=S): f=fit(d,y,x,cv); t=f['t'].iloc[0]; E_.append(dict(check=c,variable='rupees',coef=round(t.b,4),se=round(t.se,4),N=f['n']))
a('headline','r2_g1_sent','f2'); a('round 1 later','r1_g1_sent','f2'); a('held equal','r2_g1_sent','f2',['r1_g1_sent']); a('giving','r2_g2_sent','f2'); a('women senders','r2_g1_sent','f2',(),S[S.player1_gender==1]); a('men senders','r2_g1_sent','f2',(),S[S.player1_gender==0]); a('round 1 same','r1_g1_sent','f1')
pd.DataFrame(E_).to_csv(OUT+'site_estimates.csv',index=False); print(pd.DataFrame(E_))
