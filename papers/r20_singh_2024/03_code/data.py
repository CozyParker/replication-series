"""Build the author's data sets from the raw files. No single answers are written to disk."""
import os, re, functools, numpy as np, pandas as pd
SRC = os.environ['R20_SOURCE']+'/Data/Raw_data/'; SUB = ['math', 'telugu', 'english']
raw = lambda f, c=None: pd.read_stata(f'{SRC}{f}.dta', convert_categoricals=False, columns=c)
SCORE = [f'{s}_per_common' for s in SUB]+[f'{s}_per' for s in SUB]
# the school that the author leaves out; its number is read from the author's do-file and not kept here
DROP = [float(x) for x in re.findall(r'drop if an_schcd==(\d+)', open(os.environ['R20_SOURCE']+'/Code/1_data_preparation.do', errors='ignore').read())]
def low(d): return d.rename(columns={c: c.lower() for c in d})
def info():
    s = raw('sch_info'); s['an_schcd'] = s.an_schcd.astype(float); return s
@functools.lru_cache(None)
def pupils():
    """Pupils with an official test, with the retest where there is one (author's part III)."""
    r = raw('ap_retest_pooled', ['StudentID', 'an_schcd', 'Class']+SCORE); r = low(r[r.Class == 4])
    r['studentid'] = pd.to_numeric(r.studentid, errors='coerce')
    r = pd.concat([r[r.studentid.isna()], r[r.studentid.notna()].drop_duplicates('studentid')])
    p = low(raw('ap_paper_pooled', ['StudentID', 'an_schcd', 'Schoolmanagement', 'Tablet', 'Tablet_a', 'Gender', 'setType']+SCORE))
    p = p[p.settype.notna() & (p.settype != 0)]; m = p.schoolmanagement.replace('', np.nan); k = m.rank(method='dense'); p['private'] = np.where(m.isna(), np.nan, k > 5)
    p = p[~p.an_schcd.isin(DROP)].assign(paper=1.)
    t = low(raw('ap_tablet_pooled', ['StudentID', 'an_schcd', 'Schoolmanagement', 'Tablet', 'Tablet_a', 'Gender', 'EnglishSet', 'MathSet', 'TeluguSet']+SCORE))
    t = t[~((t.teluguset == '') & (t.mathset == '') & (t.englishset == ''))]; m = t.schoolmanagement.replace('', np.nan); k = m.rank(method='dense'); t['private'] = np.where(m.isna(), np.nan, k > 7); t = t.assign(paper=0.)
    a = pd.concat([t, p], ignore_index=True); a['studentid'] = pd.to_numeric(a.studentid, errors='coerce')
    q = r[r.studentid.notna()][['studentid']+[c for c in SCORE]].rename(columns={c: 'retest_'+c for c in SCORE}).assign(matched=True)
    a = a.merge(q, on='studentid', how='left'); a['matched'] = a.matched.notna()
    s = info()[['an_schcd', 'MandalName', 'Cluster']]; a['an_schcd'] = a.an_schcd.astype(float); a = a.merge(s, on='an_schcd', how='left')
    a['clusterid'] = a.Cluster.replace('', np.nan)
    for v in SUB: a['gap_'+v] = a[v+'_per_common']-a['retest_'+v+'_per_common']
    return a
def classes():
    """One row per school from the author's file of classes."""
    c = ['an_schcd', 'tabletdata', 'clusterid']+[f'{s}_{k}' for s in SUB for k in ['cluster', 'cluster4', 'comp1', 'comp2']]
    c += [f'csf_{s}_{k}' for s in ['math', 'telugu', 'eng'] for k in ['class_meanscore', 'class_std', 'index_homogeneity', 'non_response_rate']]
    d = raw('ap_pooled_clustering', c+['private', 'studentid']); g = d.groupby('an_schcd'); o = g[c[1:]+['private']].mean(); o['pupils'] = g.size(); return o.reset_index()

def few(o, rows, cols):
    """Counts of schools below five are not written to the public files."""
    o = o.copy(); o[cols] = o[cols].astype(object); o.loc[rows, cols] = 'fewer than 5'; return o
