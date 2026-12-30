"""Looks added after the lock. Labelled as added later in every text."""
from data import *
R=[]; B0=['base_days_absent']
def add(l,w,r,n='',note=''): R.append(dict(look=l,what=w,coef=r.get('b'),se=r.get('se'),p=r.get('p'),lo=r.get('lo'),hi=r.get('hi'),n=n,note=note))
# A1: the lowest answers cut, although 6 in 10 answers are the lowest: a share of the zeros is taken out by weight
s=d.dropna(subset=['missdays','treatment']+B0); t=s.treatment==1; z=t&(s.missdays==0); add('A1','bicycle schools: share of answers that are zero',dict(b=s.w[z].sum()/s.w[t].sum()),int(t.sum()))
u=(1-full.missdays.notna()[full.treatgroup==0].mean()/full.missdays.notna()[full.treatgroup>0].mean())
for q in (.043,.049,round(u,3),.12,.15):
    v=s.copy(); v['w2']=v.w; v.loc[z,'w2']=v.w[z]*(1-q*s.w[t].sum()/s.w[z].sum()); f=fit(v,'missdays',['treatment']+B0,w='w2'); add('A1',f'{100*q:.1f}% of the bicycle girls, all with zero days missed, taken out',f['t'].loc['treatment'],f['n'])
# A2: five girls whose own mark differs from that of their school
S=d.groupby(SCH).treatment.agg(lambda v:v.mode()[0]); f=fit(d.assign(tb=d[SCH].map(S)),'missdays',['tb']+B0); add('A2','group taken from the school',f['t'].loc['tb'],f['n'])
# A3: order of the questions
d['ord']=d.beforebikes; d['Bord']=d.treatment*d.ord
for y,c in (('missdays',B0),('latedays',['base_days_late'])):
    f=fit(d,y,['treatment','ord','Bord']+c); add('A3',f'{y}: absence first against bicycles first, girls without a bicycle',f['t'].loc['ord'],f['n']); add('A3',f'{y}: the same, girls with a bicycle',lc(f,dict(ord=1,Bord=1)),f['n'])
f=fit(d,'latedays',['treatment','ord','Bord','base_days_late']); add('A3','latedays: difference of the effect by order',f['t'].loc['Bord'],f['n'],f"bicycles first {f['t'].b['treatment']:.4f}, absence first {lc(f,dict(treatment=1,Bord=1))['b']:.4f}")
f=fit(d[d.missdays.notna()],'ord',['treatment'],w='one'); add('A3','absence first: share of the girls who answered, bicycle less no bicycle',f['t'].loc['treatment'],f['n'])
# A4: girls with a school record but no survey answer after the bicycles have weight zero
for y,l in (('TotalDaysMissedT12019','first count'),('TotalDaysMissedT22019','second count')):
    q=d.dropna(subset=[y,'treatment']); f=fit(d,y,['treatment'],w='one',fe='base_grade'); add('A4',f'school records 2019, {l}, no weights',f['t'].loc['treatment'],f['n'],f"{int((q.w>0).sum())} of {len(q)} girls count in the weighted result")
# A5: bicycle schools have a record for more girls; the bicycle girls with the fewest days missed are taken out until the shares are equal
for y,l in (('TotalDaysMissedT12019','first count'),('TotalDaysMissedT22019','second count')):
    h=d[y].notna(); q=1-h[d.treatment==0].mean()/h[d.treatment==1].mean(); add('A5',f'{l}: share of girls with a record, no bicycle',dict(b=h[d.treatment==0].mean())); add('A5',f'{l}: share of girls with a record, bicycle',dict(b=h[d.treatment==1].mean()))
    for w,n in (('w','with weights'),('one','no weights')):
        v=d.dropna(subset=[y,'treatment']).copy(); v['w0']=v.w if w=='w' else 1.; t=v[v.treatment==1].sort_values(y); cut=q*t.w0.sum(); left=(t.w0.cumsum()-cut).clip(lower=0); v['w2']=v.w0; v.loc[t.index,'w2']=np.minimum(left,t.w0); f=fit(v,y,['treatment'],w='w2',fe='base_grade'); add('A5',f'school records 2019, {l}, {100*q:.1f}% of the bicycle girls with the fewest days missed taken out, {n}',f['t'].loc['treatment'],f['n'])
# A6: does the starting link last? Girls without a bicycle, teased before against never
f=fit(d.assign(BT=d.treatment*d['T']),'missdays',['treatment','T','BT']); add('A6','after, girls without a bicycle: teased before less never teased',f['t'].loc['T'],f['n'])
# A7: averages shown in the pictures, and the length of the way among girls with an answer of their own (whole numbers; the others were filled in by the authors)
for t,l in ((0,'no bicycle'),(1,'bicycle')):
    for y,m in (('missdays','days missed in a week'),('TotalDaysMissedT12019','school records 2019, first count')): q=d[(d.treatment==t)&d[y].notna()]; add('A7',f'weighted average, {m}, {l}',dict(b=np.average(q[y],weights=q.w)),len(q))
q=d.base_time_to_school.dropna(); q=q[q%1==0]; add('A7','more than 90 minutes to school before, share of girls with an answer of their own',dict(b=(q>90).mean()),len(q))
R=pd.DataFrame(R); R.round(5).to_csv(OUT+'added.csv',index=False); print(R.round(4).to_string())
