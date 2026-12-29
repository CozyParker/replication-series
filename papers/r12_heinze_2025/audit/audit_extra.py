"""Extra looks. Usage: python -I audit_extra.py <package folder>"""
import sys,importlib.util,pathlib,io,contextlib,numpy as np
s=importlib.util.spec_from_file_location('a',pathlib.Path(__file__).with_name('audit_independent.py'));a=importlib.util.module_from_spec(s)
s.loader.exec_module(a)
g=a.g;Q,E=a.Q,a.E;T='number_terms_reservations_women';g['before']=g[T]-g[Q];g['pr']=g[Q]*g.before
bad=((g[Q]+g[E])>g[T]).sum();print('councils where current+previous quota exceed reported terms',bad,'| same if terms exclude the current one',(g[E]>g[T]).sum())
print('P7 and T5 with the current term taken out')
for v in a.ALL+['idx']:
    b,se,p,n=a.reg(v,[Q,'overall_percent_open_gp','pilgrimage_sites','before'],False);print('  ',v[:30],'%.4f p %.4f'%(b[0],p[0]),n)
print('T5',a.reg('idx',[Q,'before','pr']))
X=['sarpanch_age','sarpanch_education','sarpanch_political_experience','sarpanch_entered_GP_building','sarpanch_gram_sabha_pre_election']
d=g.dropna(subset=X).reset_index(drop=True);rng=np.random.default_rng(3)
for v in (a.H,'idx'):
    for fe in (False,True):
        r=[]
        for _ in range(3000):
            s=d.iloc[rng.integers(0,len(d),len(d))];Z=[s[Q].values,np.ones(len(s))] if not fe else [s[Q].values]+[(s.block==b).values.astype(float) for b in s.block.unique()]
            raw=np.linalg.lstsq(np.column_stack(Z).astype(float),s[v].values,rcond=None)[0][0];adj=np.linalg.lstsq(np.column_stack(Z+[s[x].values for x in X]).astype(float),s[v].values,rcond=None)[0][0];r.append(adj/raw)
        print('share left, 95%% bootstrap interval',v,'blocks' if fe else 'no blocks',np.round(np.percentile(r,[2.5,50,97.5]),2))
print('women presidents through a quota',(g[Q]==1).sum()/(g.sarpanch_female==1).sum())
