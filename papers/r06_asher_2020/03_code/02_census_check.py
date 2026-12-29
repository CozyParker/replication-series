"""Independent Census 2011 test from SHRUG 2.2. Usage: python -I 02_census_check.py <folder with unzipped csv> <outdir>"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import glob, numpy as np, pandas as pd
from rd import iv
S, OUT = sys.argv[1:3]
rd = lambda n: pd.read_csv(glob.glob(f'{S}/**/{n}', recursive=True)[0], low_memory=False)
def shares(p, yr):
    o = pd.DataFrame({'shrid2': p.shrid2})
    for s in 'pmf':
        q = lambda k: p[f'pc{yr}_pca_{k}_{s}']
        w = q('tot_work').where(q('tot_work') > 0)
        o[f'cult_{s}{yr}'] = (q('main_cl') + q('marg_cl')) / w
        o[f'lab_{s}{yr}'] = (q('main_al') + q('marg_al')) / w
        o[f'farm_{s}{yr}'] = o[f'cult_{s}{yr}'] + o[f'lab_{s}{yr}']
    return o
a, b, v = rd('pc01_pca_clean_shrid.csv'), rd('pc11_pca_clean_shrid.csv'), rd('pc01_vd_clean_shrid.csv')
r = rd('pmgsy_2015_shrid.csv')[['shrid2', 'road_comp_date_new']]
d = v.merge(a, on='shrid2').merge(shares(a, '01')).merge(shares(b, '11')).merge(r, how='left')
k = d.shrid2.str.split('-', expand=True); d['st'], d['dist'] = k[1], k[2]
P = d.pc01_pca_tot_p; hi = d.st.isin(['22', '23']) & (P > 750)
d = d.assign(x=P - np.where(hi, 1000, 500), fe=d.st + d.dist + hi.astype(str))
d = d[d.st.isin(['22', '24', '23', '27', '21', '08']) & (d.pc01_vd_app_pr == 0)]
d['t'] = (d.x >= 0).astype(float); d['left'] = d.x * (1 - d.t); d['right'] = d.x * d.t
d['road'] = (pd.to_datetime(d.road_comp_date_new) < '2011-03-01').astype(float)
land = d.pc01_vd_tot_irr.fillna(0) + d.pc01_vd_un_irr.fillna(0)
d = d.assign(school=(d.pc01_vd_p_sch > 0)*1., med=(d.pc01_vd_medi_fac > 0)*1., elect=(d.pc01_vd_power_supl > 0)*1.,
    irr=(d.pc01_vd_tot_irr / land.where(land > 0)).fillna(0), lland=np.log1p(land), tdist=d.pc01_vd_dist_town,
    lit=d.pc01_pca_p_lit / d.pc01_pca_tot_p, sc=d.pc01_pca_p_sc / d.pc01_pca_tot_p)
X = ['left', 'right', 'school', 'med', 'elect', 'irr', 'lland', 'tdist', 'lit', 'sc']
rows = []
for bw in (60, 84, 110):
    d['w'] = (1 - d.x.abs() / bw).clip(lower=0)
    def add(lab, y, en, X=X):
        q = iv(d, y, [en], ['t'], X, 'fe', 'w', cluster=None).iloc[0]; rows.append(dict(bw=bw, test=lab, b=q.b, se=q.se, n=int(q.n)))
    add('first stage', 'road', 't')
    for y in ('farm', 'cult', 'lab'):
        for s in 'pmf':
            add(f'{y}_{s} 2011', f'{y}_{s}11', 'road'); add(f'{y}_{s} 2011, 2001 share held', f'{y}_{s}11', 'road', X + [f'{y}_{s}01'])
        add(f'placebo {y}_p 2001', f'{y}_p01', 'road')
o = pd.DataFrame(rows); print(o.round(4).to_string()); o.to_csv(f'{OUT}/census_check.csv', index=False)
