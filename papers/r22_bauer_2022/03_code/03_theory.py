"""Theory test, as locked in 07_theory_plan.md: is a rise in uncertainty stronger than an equal fall?"""
from data import *
R=[]; rng=np.random.default_rng(23)
def split(d,y,c=0.,se='HC0',x=('mps',)):
    d=d.assign(rise=(d.mpu-c).clip(lower=0),fall=(d.mpu-c).clip(upper=0)); f=fit(d,y,['rise','fall',*x],se); t=f['t']; V=f['V']; g=t.b.rise-t.b.fall; s=np.sqrt(V[1,1]+V[2,2]-2*V[1,2]); q=stats.t.ppf(.975,f['df']); return dict(rise=t.b.rise,rise_p=t.p.rise,fall=t.b.fall,fall_p=t.p.fall,diff=g,diff_se=s,diff_p=2*stats.t.sf(abs(g/s),f['df']),lo=g-q*s,hi=g+q*s,n=f['n'],n_rise=int(((d.mpu>c)&d[y].notna()).sum()))
def a(k,w,**r): R.append(dict(test=k,what=w,**r))
m=split(M,'sp'); a('main','S&P 500, meetings',**m)
v='Supported' if m['diff']<0 and m['diff_p']<.05 and m['rise']<0 else 'Contradicted' if m['diff']>0 and m['diff_p']<.05 else 'Not supported'
for y in ('vix','y10','y5','usd'): a('T1',Y[y]+', meetings',**split(M,y))
for y in ('sp','vix','y10','y5','usd'): a('T2',Y[y]+', split at the average change',**split(M,y,M.mpu.mean()))
O=D[~D.index.isin(F.index)&D.mpu.notna()]
for y in ('sp','vix','y10','y5','usd'): a('T3',Y[y]+', ordinary days, no surprise in the data',**split(O,y,x=()))
O2=O.join(rd('tabe1_data.csv','Time').SVENY02.diff().rename('d2'))
for y in ('sp','vix','y10','y5','usd'): a('T3 added later',Y[y]+', ordinary days, 2-year yield held equal',**split(O2,y,x=('d2',)))
o=M.mpu.sort_values().index; a('T4','S&P 500, without five largest falls and rises',**split(M.drop([*o[:5],*o[-5:]]),'sp'))
a('T5','S&P 500, HC3',**split(M,'sp',se='HC3'))
A=np.column_stack([np.ones(197),M.mps]); u=M.mpu.values-A@np.linalg.lstsq(A,M.mpu.values,rcond=None)[0]; ft=M.mpu.values-u; t0=abs(m['diff']/m['diff_se']); k=0
for _ in range(9999): r=split(M.assign(mpu=ft+rng.permutation(u)),'sp'); k+=abs(r['diff']/r['diff_se'])>=t0-1e-12
a('T5','S&P 500, 9,999 reorderings',diff_p=(k+1)/10000)
R=pd.DataFrame(R); R['smallest']=2.8*R.diff_se; R.round(5).to_csv(OUT+'theory.csv',index=False); open(OUT+'verdict.txt','w').write(v+'\n'); pd.set_option('display.width',250); print(R.round(3).to_string()); print(v)
