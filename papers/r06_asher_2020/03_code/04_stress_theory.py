"""Stress tests, theory test and Census outcome on the paper's own sample.
Usage: python -I 04_stress_theory.py <mainsample.dta> <SHRUG csv folder> <outdir>"""
import sys, os, glob, warnings; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); warnings.filterwarnings('ignore')
import numpy as np, pandas as pd
from rd import iv, anderson_rubin
F, S, OUT = sys.argv[1:4]; Y = 'nco2d_cultiv_share'; FE = 'vhg_dist_id'
C = ['primary_school','med_center','elect','tdist','irr_share','ln_land','pc01_lit_share','pc01_sc_share','bpl_landed_share','bpl_inc_source_sub_share','bpl_inc_250plus']
X = ['left', 'right'] + C
d = pd.read_stata(F, convert_categoricals=False).copy(); d['w'] = d.kernel_tri_ik.astype(float)
d['v'] = d.v_pop.astype(float); d['dist'] = d.pc01_state_id.astype(str) + '_' + d.pc01_district_id.astype(str)
r = lambda n: pd.read_csv(glob.glob(f'{S}/**/{n}', recursive=True)[0], low_memory=False)
k = r('shrid1_shrid2_key.csv'); k1 = [c for c in k if c != 'shrid2' and 'shrid' in c][0]; k = k.drop_duplicates(k1)
d['shrid2'] = d.shrid.astype(str).map(k.set_index(k1).shrid2)
for yr in ('01', '11'):
    p = r(f'pc{yr}_pca_clean_shrid.csv').set_index('shrid2'); q = lambda n: p[f'pc{yr}_pca_{n}_p']; tw = q('tot_work').where(q('tot_work') > 0)
    cu, la = (q('main_cl') + q('marg_cl')) / tw, (q('main_al') + q('marg_al')) / tw
    mw = q('mainwork').where(q('mainwork') > 0)
    for n, s in dict(cult=cu, lab=la, farm=cu + la, mfarm=(q('main_cl') + q('main_al')) / mw, pop=q('tot')).items(): d[f'{n}{yr}'] = d.shrid2.map(s)
print('matched to SHRUG', d.farm11.notna().sum(), 'of', len(d), '| 2001 population identical', (d.pop01 == d.pc01_pca_tot_p).sum())
rows = []
def add(lab, dd, y=Y, X=X, w='w', cl=None):
    f = iv(dd, 'r2012', ['t'], ['t'], X, FE, w).iloc[0]; q = iv(dd, y, ['r2012'], ['t'], X, FE, w, cl).iloc[0]
    rows.append(dict(test=lab, b=q.b, se=q.se, p=2*(1-__import__('scipy.stats').stats.norm.cdf(abs(q.b/q.se))), n=int(q.n), F=(f.b/f.se)**2))
add('headline', d); add('SE clustered by district', d, cl='dist')
for b in (40, 50, 60, 70, 80): d['wb'] = (1 - d.v.abs()/b).clip(lower=0); add(f'bandwidth {b}', d, w='wb')
d['one'] = 1.; add('equal weights', d, w='one')
d['l2'], d['r2'] = d.left.astype(float)**2/1000, d.right.astype(float)**2/1000; add('quadratic', d, X=X+['l2','r2'])
add('no village controls', d, X=['left','right'])
for n in (2, 5, 10): add(f'without villages within {n} people', d[d.v.abs() > n])
for s, g in d.groupby('pc01_state_id'): add(f'without state {s} (n={len(g)})', d[d.pc01_state_id != s])
s = d[d.farm01.notna()]; add('matched villages only', s); add('  + 2001 farm share control', s, X=X+['farm01'])
add('no paved road in either record', d[(d.app_pr == 0) & (d.con00 == 0)])
for y in ('farm','cult','lab','mfarm'): add(f'Census 2011 {y}, paper sample', d, y=y+'11'); add(f'  + 2001 value', d, y=y+'11', X=X+[y+'01']); add(f'  placebo 2001 {y}', d, y=y+'01')
den = d.secc_jobs_1d_p - d.secc_nco04_1d_Y - d.secc_nco04_1d_Z
d['own'] = d.secc_nco04_1d_6_share*d.secc_jobs_1d_p/den; d['hired'] = d.secc_nco04_2d_92_share*d.secc_jobs_2d_p/den
assert (d.own + d.hired - d[Y]).abs().max() < 1e-5   # the paper's outcome = own-farm + hired farm codes
d['gap'] = d[Y] - d.farm11; d['gap_m'] = d[Y] - d.mfarm11; d['move'] = d.nco2d_manlab_share
add('SECC own-farm code only', d, y='own'); add('SECC hired farm code only', d, y='hired'); add('SECC manual labour', d, y='move')
add('SECC effect minus Census farm effect', d, y='gap'); add('SECC effect minus Census main-worker farm effect', d, y='gap_m')
m = d[d.t == 0][[Y,'own','hired','move','farm11','cult11','lab11','mfarm11']].mean(); print('means below cut-off'); print(m.round(3).to_string()); m.round(4).to_csv(f'{OUT}/means_below_cutoff.csv', header=['mean'])
for c in C: add('balance '+c, d, y=c, X=['left','right'])
o = pd.DataFrame(rows); print(o.round(3).to_string()); o.to_csv(f'{OUT}/stress.csv', index=False)
# theory 1: plan fixed beforehand in 07_theory_plan.md
z = np.log1p(d.tdist.astype(float)); d['z'] = z - z.mean()
for a in ('r2012', 't', 'left', 'right'): d[a+'_z'] = d[a]*d.z
T = []
for y in (Y, 'nco2d_manlab_share', 'farm11'):
    q = iv(d, y, ['r2012','r2012_z'], ['t','t_z'], X+['z','left_z','right_z'], FE, 'w'); T.append(dict(outcome=y, test='interaction', b=q.b.iloc[1], se=q.se.iloc[1], n=q.n.iloc[0]))
    med = d.tdist.median()
    for l, m in (('near', d.tdist <= med), ('far', d.tdist > med)): q = iv(d[m], y, ['r2012'], ['t'], X, FE, 'w').iloc[0]; T.append(dict(outcome=y, test=l, b=q.b, se=q.se, n=q.n))
T = pd.DataFrame(T); print('median distance', med); print(T.round(3).to_string()); T.to_csv(f'{OUT}/theory.csv', index=False)
