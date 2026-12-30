"""05_comparison.csv and site_estimates.csv."""
from data import *
m=pd.read_csv(OUT+'match.csv',dtype=dict(printed=str)); X=['mps','mpu']; H=fit(M,'y10',X)['t'].loc['mpu']; Q='accepted manuscript read through a web tool'
rows=[dict(spec='Headline',outcome='10-year Treasury yield, change on uncertainty, surprise held equal',paper_coef=.68,paper_se=round(.68/2.82,3),paper_n=197,my_coef=round(H.b,4),my_se=round(H.se,4),my_n=197,sign_match=True,sig_match=True,ratio=round(H.b/.68,3),grade='Exact',table_ref='Table 4, 10-year nominal yield, column 2',note='paper_se is 0.68 divided by the printed t-statistic 2.82; '+Q)]
for _,r in m.iterrows(): p=float(r.printed); rows.append(dict(spec='P1',outcome=f'{r.row}, {r.column}',paper_coef=r.printed,my_coef=r.ours,sign_match=p*r.ours>=0 or abs(r.ours)<.005,ratio=round(r.ours/p,3) if p else '',grade='Exact' if r.match else 'Within one unit of the last digit' if r.within_one_unit else 'Different',table_ref='Table '+str(r.table),note='judged at the printed digits; '+Q))
pd.DataFrame(rows).astype(dict(paper_n='Int64',my_n='Int64')).to_csv('../05_comparison.csv',index=False)
E_=[]; W=M.drop(pd.Timestamp('2011-08-09')); O=D[~D.index.isin(F.index)]
def a(c,v,d,y,x=X): f=fit(d,y,x); t=f['t'].loc['mpu']; E_.append(dict(check=c,variable=v,coef=round(t.b,4),se=round(t.se,4),N=f['n']))
a('headline','10-year yield',M,'y10'); a('without 9 August 2011','10-year yield',W,'y10'); a('before July 2007','10-year yield',M[M.index<'2007-07-01'],'y10'); a('after June 2009','10-year yield',M[M.index>'2009-06-30'],'y10')
a('ordinary days','10-year yield',O,'y10',['mpu']); a('shares','S&P 500',M,'sp'); a('shares without 9 August 2011','S&P 500',W,'sp')
pd.DataFrame(E_).to_csv(OUT+'site_estimates.csv',index=False); print(pd.DataFrame(E_))
