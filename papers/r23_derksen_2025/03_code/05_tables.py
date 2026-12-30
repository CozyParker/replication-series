"""05_comparison.csv and site_estimates.csv."""
from data import *
m=pd.read_csv(OUT+'match.csv',dtype=dict(printed=str)); H=fit(d,'h_test',G+X2)['t'].loc['Aonly']
rows=[dict(spec='Headline',outcome='Tested for HIV (human immunodeficiency virus), offer of an appointment only',paper_coef=.159,paper_se=.030,paper_n=1232,my_coef=round(H.b,4),my_se=round(H.se,4),my_n=1232,sign_match=True,sig_match=True,ratio=round(H.b/.159,3),grade='Exact',table_ref='Table 2, column 2',note='manuscript of 10 June 2024 in the package')]
for _,r in m.iterrows(): p=float(r.printed); rows.append(dict(spec='P1',outcome=f'{r.row}, column {r.column}',paper_coef=r.printed,my_coef=r.ours,sign_match=p*r.ours>=0 or abs(r.ours)<.0005,ratio=round(r.ours/p,3) if p else '',grade='Exact' if r.match else 'Within one unit of the last digit' if r.within_one_unit else 'Different',table_ref='Table '+str(r.table),note="judged at the printed digits; read from the authors' result files"))
pd.DataFrame(rows).astype(dict(paper_n='Int64',my_n='Int64')).to_csv('../05_comparison.csv',index=False)
t=pd.read_csv(OUT+'theory.csv'); c=pd.read_csv(OUT+'checks.csv'); a=pd.read_csv(OUT+'added.csv'); E=[]
def e(k,df,w,N=None): r=df[df.what==w].iloc[0]; E.append(dict(check=k,variable='tested',coef=round(r.coef,4),se=round(r.se,4),N=int(N or r.n)))
e('headline',c,'headline: appointment only'); e('stake',c,'stake'); e('both',c,'both'); e('0 to 3 tests',t,'effect of appointment: 0 to 3 tests'); e('4 or more tests',t,'effect of appointment: 4 or more'); e('within 14 days',a,'tested within 14 days: appointment'); e('within 30 days',a,'tested within 30 days: appointment'); e('no controls',c,'no controls')
pd.DataFrame(E).to_csv(OUT+'site_estimates.csv',index=False); print(pd.DataFrame(E))
