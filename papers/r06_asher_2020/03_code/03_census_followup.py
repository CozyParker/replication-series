"""Follow-up to the Census test, chosen AFTER seeing 02_census_check.py: exploratory. Same usage."""
import sys, os, runpy; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import io, contextlib, warnings, pandas as pd; warnings.filterwarnings('ignore')
with contextlib.redirect_stdout(io.StringIO()): g = runpy.run_path(f'{H}/02_census_check.py')
d, X, iv, OUT = g['d'].copy(), g['X'], g['iv'], sys.argv[2]
from rd import anderson_rubin
d['w'] = (1 - d.x.abs() / 84).clip(lower=0); d['cl'] = d.st + d.dist
b = g['b']; m = b.set_index('shrid2'); mw = m.pc11_pca_mainwork_p.where(m.pc11_pca_mainwork_p > 0)
d['main_farm'] = d.shrid2.map((m.pc11_pca_main_cl_p + m.pc11_pca_main_al_p) / mw)
d['popratio'] = d.shrid2.map(m.pc11_pca_tot_p) / d.pc01_pca_tot_p
c = pd.to_datetime(d.road_comp_date_new)
d['road_ever'] = c.notna()*1.; d['road2010'] = (c < '2010-03-01')*1.; d['road2009'] = (c < '2009-03-01')*1.
rows = []
def add(lab, dd, y='farm_p11', en='road', X=X, cl=None):
    fs = iv(dd, en, ['t'], ['t'], X, 'fe', 'w').iloc[0]; q = iv(dd, y, [en], ['t'], X, 'fe', 'w', cl).iloc[0]
    rows.append(dict(test=lab, b=q.b, se=q.se, lo=q.b-1.96*q.se, hi=q.b+1.96*q.se, n=int(q.n), first=fs.b, F=(fs.b/fs.se)**2))
add('planned: farm share, all workers', d); add('SE clustered by district', d, cl='cl')
add('main workers only', d, 'main_farm'); add('road before Mar 2010', d, en='road2010'); add('road before Mar 2009', d, en='road2009')
add('road at any date to Jan 2015', d, en='road_ever'); add('population 2011/2001 between 0.8 and 1.6', d[d.popratio.between(.8, 1.6)])
for n, s in {'22':'Chhattisgarh','23':'Madhya Pradesh','24':'Gujarat','27':'Maharashtra','21':'Odisha','08':'Rajasthan'}.items(): add('without '+s, d[d.st != n])
for k in (2, 5, 10): add(f'without villages within {k} people', d[d.x.abs() > k])
rf = iv(d, 'farm_p11', ['t'], ['t'], X, 'fe', 'w').iloc[0]; print('reduced form', rf.b, rf.se)
print('AR 95%', anderson_rubin(d, 'farm_p11', 'road', 't', X, 'fe', 'w'))
s = d[(d.w > 0) & (d.road == 1)]; print('mean years since road at Mar 2011', ((pd.Timestamp('2011-03-01') - pd.to_datetime(s.road_comp_date_new)).dt.days / 365.25).mean())
print('mean farm share below cut-off', d[(d.w > 0) & (d.t == 0)].farm_p11.mean())
o = pd.DataFrame(rows); print(o.round(3).to_string()); o.to_csv(f'{OUT}/census_followup.csv', index=False)
