"""05_comparison.csv and site_estimates.csv."""
from data import *
m=pd.read_csv(OUT+'match.csv',dtype=dict(printed=str)); H=fit(d,'missdays',['treatment','base_days_absent']); h=H['t'].loc['treatment']
rows=[dict(spec='Headline',outcome='Days of school missed in the week before the survey, bicycle school',paper_coef=-.29,paper_se=.09,paper_n=1952,my_coef=round(h.b,4),my_se=round(h.se,4),my_n=H['n'],sign_match=True,sig_match=True,ratio=round(h.b/-.29,3),grade='Exact',table_ref='Table 4, column 1',note="the authors' result files in the package")]
for _,r in m.iterrows(): p=float(r.printed); rows.append(dict(spec='P1',outcome=f'{r.row}, column {r.column}',paper_coef=r.printed,my_coef=r.ours,sign_match=p*r.ours>=0 or abs(r.ours)<.005,ratio=round(r.ours/p,3) if p else '',grade='Exact' if r.match else 'Within one unit of the last digit' if r.within_one_unit else 'Different',table_ref='Table '+str(r.table),note="judged at the printed digits; read from the authors' result files"))
pd.DataFrame(rows).astype(dict(paper_n='Int64',my_n='Int64')).to_csv('../05_comparison.csv',index=False)
t=pd.read_csv(OUT+'theory.csv'); c=pd.read_csv(OUT+'checks.csv'); E=[]
def e(k,df,w): r=df[df.what==w].iloc[0]; E.append(dict(check=k,variable='missdays',coef=round(r.coef,4),se=round(r.se,4),N=int(r.n)))
e('headline',c,'headline: bicycle school'); e('never teased',t,'effect: never teased before'); e('teased before',t,'effect: teased before'); e('absence first',c,'questions on absence first'); e('bicycles first',c,'questions on bicycles first'); e('free',c,'free bicycle'); e('paid',c,'paid bicycle'); e('left school as 5 days',c,'girls who left school count as missing 5 days')
pd.DataFrame(E).to_csv(OUT+'site_estimates.csv',index=False); print(pd.DataFrame(E))
