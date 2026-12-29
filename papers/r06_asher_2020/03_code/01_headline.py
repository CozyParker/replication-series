"""Headline and first stage from the authors' file. Usage: python -I 01_headline.py <pmgsy_working_aer_mainsample.dta> <outdir>"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd
from rd import iv, anderson_rubin
X = ['left','right','primary_school','med_center','elect','tdist','irr_share','ln_land','pc01_lit_share',
     'pc01_sc_share','bpl_landed_share','bpl_inc_source_sub_share','bpl_inc_250plus']
T = {'nco2d_cultiv_share':(-.092,.043),'nco2d_manlab_share':(.072,.043),
     'secc_inc_cultiv_share':(-.030,.044),'secc_inc_manlab_share':(-.011,.044)}
d = pd.read_stata(sys.argv[1], convert_categoricals=False); W = 'kernel_tri_ik'
rows = []
for y,(pb,ps) in T.items():
    r = iv(d, y, ['r2012'], ['t'], X, 'vhg_dist_id', W).iloc[0]
    rows.append(dict(outcome=y, paper_b=pb, paper_se=ps, b=r.b, se=r.se, n=int(r.n)))
f = iv(d, 'r2012', ['t'], ['t'], X, 'vhg_dist_id', W).iloc[0]
rows.append(dict(outcome='first_stage_bw84', b=f.b, se=f.se, n=int(f.n)))
out = pd.DataFrame(rows); print(out.round(4).to_string())
print('Anderson-Rubin 95%:', anderson_rubin(d, 'nco2d_cultiv_share', 'r2012', 't', X, 'vhg_dist_id', W))
out.to_csv(os.path.join(sys.argv[2], 'headline.csv'), index=False)
