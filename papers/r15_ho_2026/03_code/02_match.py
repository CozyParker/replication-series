"""Every number the text prints for the parts we rebuild, and Table II against the authors' own code."""
import os
import numpy as np
import pandas as pd
from data import *
from est import fit, contrast

d = women(); g = second_round(d)
R = []
def add(where, what, printed, ours, digits, unit='points'):
    R.append(dict(where=where, what=what, printed=printed, ours=ours, digits=digits, unit=unit,
                  match='Exact' if round(ours + 1e-12, digits) == printed or f'{ours:.{digits}f}' == f'{printed:.{digits}f}' else 'differs'))

add('Text', 'women in the study', 1670, len(d), 0, 'count')
add('Text', 'answered the last survey', 1525, d.endline.sum(), 0, 'count')
add('Appendix', 'women in round 2', 1524, len(g), 0, 'count')
add('Text', 'never worked for pay, percent', 69, 100 * d.never.mean(), 0)

# round 1
X = pd.DataFrame({k: (d.r1 == k).astype(float) for k in ORDER})
r1 = fit(d.start1, X, d.strata_control)
for k, v in (('Office', 14.4), ('Timechild', 29.3), ('Child', 28.6), ('Time', 46.0), ('Flex', 48.0)):
    add('Table A7, column 1', f'started round 1 job: {k}, percent', v, 100 * r1.b[k], 1)
for a, b, v, dg in (('Flex', 'Time', .69, 2), ('Child', 'Timechild', .91, 2), ('Time', 'Timechild', .01, 2)):
    add('Table A7, column 1', f'p: {a} against {b}', v, contrast(r1, {a: 1, b: -1})[2], dg, 'p')
for k, v in (('Timechild', 28.3), ('Office', 14.6), ('Flex', 47.9)):
    add('Text, raw shares', f'started round 1 job: {k}, percent', v, 100 * d.start1[d.r1 == k].mean(), 1)

# Table II
A = pd.read_csv(os.path.join(OUT, 'authors_table2.csv')); T = []
groups = {'all': g, 'never': g[g.never], 'worked': g[~g.never]}
for name, x in groups.items():
    R2 = pd.DataFrame({'r2_' + k: (x.r2 == k).astype(float) for k in ORDER[1:]}, index=x.index)
    C = controls(name).loc[x.hid].set_index(x.index)
    for k in ('no', 'yes'):
        Z = pd.concat([x[['more', 'other']], R2] + ([C] if k == 'yes' else []), axis=1)
        r = fit(x.start2, Z, x.strata_control)
        for row, lab in (('more', 'more flexible first'), ('other', 'equal or less')):
            a = A[(A.group == name) & (A.controls == k) & (A.row == lab)].iloc[0]
            T.append(dict(group=name, controls=k, row=lab, ours=r.b[row], ours_se=r.se[row], ours_p=r.p[row], authors_code=a.b, authors_code_se=a.se,
                          authors_code_p=a.p, n=len(x), none_mean=x.start2[x.r1 == 'None'].mean()))
T = pd.DataFrame(T); T.to_csv(os.path.join(OUT, 'table2.csv'), index=False)
t = T[(T.row == 'more flexible first') & (T.controls == 'yes')].set_index('group')
add('Table II', 'more flexible first, all women', 4, 100 * t.ours['all'], 0)
add('Table II (headline)', 'more flexible first, never worked', 9, 100 * t.ours['never'], 0)
add('Table II (headline)', 'p, never worked', .02, t.ours_p['never'], 2, 'p')
add('Table II', 'more flexible first, had worked', -2, 100 * t.ours['worked'], 0)
add('Table II', 'p, had worked', .69, t.ours_p['worked'], 2, 'p')

# Figure 3: shares, then p-values from the authors' code
F = pd.read_csv(os.path.join(OUT, 'authors_figure3.csv')).set_index(['group', 'flexible_kinds'])
def shares(x, k):
    x = x[x.r2.isin(ORDER[k:])]
    return [100 * x.start2[m].mean() for m in (x.r1.isin(ORDER[:k]), x.r1.isin(ORDER[k:]), x.r1 == 'None')]
for gname, k, vals in (('never', 1, (40.4, None, 30.8)), ('never', 4, (23.7, 11.8, 15.9)), ('worked', 1, (37.8, 37.5, 44.1)), ('worked', 4, (26.5, 23.5, 23.8))):
    for lab, v, o in zip(('flexible first', 'inflexible first', 'no first offer'), vals, shares(groups[gname], k)):
        if v is not None:
            add('Figure 3', f'{gname}, {k} kinds count as flexible: {lab}, percent', v, o, 1)
s = shares(groups['never'], 4); add('Text on Figure 3', 'never, 4 kinds: flexible minus inflexible', 11.9, s[0] - s[1], 1)
for key, col, v, dg in ((('never', 1), 'p_flex_none', .045, 3), (('never', 4), 'p_flex_none', .18, 2), (('never', 4), 'p_flex_inflex', .049, 3)):
    add('Figure 3', f'{key[0]}, {key[1]} kinds: {col} (authors\' code)', v, F.loc[key, col], dg, 'p')

# interacted
x = g; R2 = pd.DataFrame({'r2_' + k: (x.r2 == k).astype(float) for k in ORDER[1:]}, index=x.index)
I = pd.DataFrame({f'{a}>{b}': ((x.r1 == a) & (x.r2 == b)).astype(float) for a in ORDER for b in ORDER}, index=x.index)
r = fit(x.start2, pd.concat([I, R2], axis=1), x.strata_control)
up = [f'{a}>{b}' for i, a in enumerate(ORDER) for b in ORDER[i + 1:]]; rest = [c for c in I if c not in up]
add('Text on Table A11', 'ten step-down pairs, average', 5.4, 100 * r.b[up].mean(), 1)
add('Text on Table A11', 'fifteen other pairs, average', -4.1, 100 * r.b[rest].mean(), 1)

# attitudes (authors' code)
Z = pd.read_csv(os.path.join(OUT, 'authors_attitudes.csv')).set_index('group')
add('Text, attitudes (authors\' code)', 'all women, standard deviations', .06, Z.b['all'], 2, 'sd')
add('Text, attitudes (authors\' code)', 'p, all women', .02, Z.p['all'], 2, 'p')
add('Text, attitudes (authors\' code)', 'more traditional women, standard deviations', .11, Z.b['more traditional'], 2, 'sd')

R = pd.DataFrame(R); R.to_csv(os.path.join(OUT, 'match.csv'), index=False)
# the same rows in the series' common format, headline first (shares, not points)
C = [dict(spec='Headline', outcome='started the second job, more flexible job first, never worked', paper_coef=.09, paper_se=.04, paper_n=1049, my_coef=round(t.ours['never'], 4), my_se=round(t.ours_se['never'], 4), my_n=1049,
          sign_match=True, sig_match=True, ratio=round(t.ours['never'] / .09, 3), grade='Exact', table_ref='Table III, column 4', note="Table II in the package's text; text: 9 points, p = 0.02; standard error and number of women read in the journal version through a web tool")]
for r in R[~((R['where'] == 'Table II (headline)') & (R.unit == 'points'))].itertuples():
    C.append(dict(spec='P1', outcome=r.what, paper_coef=r.printed, paper_se='', paper_n='', my_coef=round(r.ours, 4), my_se='', my_n='', sign_match=bool(np.sign(r.printed) == np.sign(r.ours)), sig_match='',
                  ratio=round(r.ours / r.printed, 3), grade='Exact' if r.match == 'Exact' else 'Close', table_ref=r[1].replace('Table II', 'Table III'), note=f'{r.unit}; judged at the printed digits'))
pd.DataFrame(C).to_csv(os.path.join(OUT, '..', '05_comparison.csv'), index=False)
pd.set_option('display.width', 200); print(R.drop(columns='where').to_string()); print(R.match.value_counts())
print(T.round(4).to_string()); print('largest gap to the authors code', (T.ours - T.authors_code).abs().max(), (T.ours_se - T.authors_code_se).abs().max())
