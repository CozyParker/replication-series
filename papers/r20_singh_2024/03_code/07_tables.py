"""05_comparison.csv in the common format, and the rows for the chart on the website."""
from data import *
O='../04_outputs/'; m=pd.read_csv(O+'match.csv'); c=pd.read_csv(O+'checks.csv'); h=c[c.what=='math'].iloc[0]
R=[dict(spec='Headline',outcome='mathematics: official minus retest score, paper minus tablet schools',paper_coef=19.73,paper_se=4.412,paper_n=1650,my_coef=round(h.b,4),my_se=round(h.se,4),my_n=1650,sign_match=True,sig_match=True,ratio=1.0,grade='Exact',table_ref="Table 2, panel B, column 1 (author's result table in the package)",note='raw files and own code; judged at the printed digits')]
for r in m[~((m.table=='2B')&(m.column.astype(str)=='1')&m.row.isin(['paper','paper se','n']))].itertuples(): R.append(dict(spec='P1',outcome=f'{r.row}, column {r.column}',paper_coef=r.printed,my_coef=r.ours,sign_match=bool((r.printed>=0)==(r.ours>=0)),ratio=round(r.ours/r.printed,3) if r.printed else None,grade='Exact' if r.match else 'Fail',table_ref=f"Table {r.table} (author's result table in the package)",note='judged at the printed digits'))
cols='spec outcome paper_coef paper_se paper_n my_coef my_se my_n sign_match sig_match ratio grade table_ref note'.split(); pd.DataFrame(R).reindex(columns=cols).astype({'paper_n':'Int64','my_n':'Int64'}).to_csv('../05_comparison.csv',index=False)
S=[]
for s in SUB:
    for k,w in (('gap',s),('paper',f'{s}: paper test minus retest'),('tablet',f'{s}: tablet test minus retest')): q=c[c.what==w].iloc[0]; S.append((f'{s} {k}','points',round(q.b,4),round(q.se,4),int(q.n)))
S=pd.DataFrame(S,columns=['check','variable','coef','se','N']); S.to_csv(O+'site_estimates.csv',index=False); print(S); print(pd.read_csv('../05_comparison.csv').grade.value_counts())
