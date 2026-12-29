"""Every number in Tables 3, 4, A1, A2 and A5 of the package, against our own regressions."""
import csv, re
from data import *
from est import *
m = monthly(); T = os.path.join(os.environ['R17_SOURCE'], '3_tables'); R = []
def printed(f):
    rows = [[re.sub(r'\\sym\{\**\}|[="()]', '', c).strip() for c in r] for r in csv.reader(open(os.path.join(T, f)))]; return [r for r in rows if r]
def put(tab, col, what, p, x):
    if p in ('', None): return
    q = len(p.split('.')[1]) if '.' in p else 0; R.append(dict(table=tab, column=col, what=what, printed=float(p), ours=x, digits=q, match='Exact' if abs(round(x, q) - float(p)) < 10 ** -q / 2 + 1e-12 else ('Close' if abs(x - float(p)) < .1 * abs(float(p)) else 'No')))
NAME = dict(treatXpooled='on', linesXpooled='team_on', fixedXpooled='fixed_on', surpriseXpooled='rot_on', fixedXafter='fixed_after', surpriseXafter='rot_after', **{f'freq{f}X{a}Xpooled': f'{b}{f}_on' for f in (1, 2, 3) for a, b in (('surpr', 'rot'), ('fixed', 'fixed'))}, **{c: c for c in SPILL})
def compare(tab, rows, cols):
    """cols: list of (outcome, regressors, sample)"""
    fit = [reg(q, y, X) for y, X, q in cols]
    for i, r in enumerate(rows):
        lab = r[0]
        for c, (f, (y, X, q)) in enumerate(zip(fit, cols), 1):
            if c >= len(r): continue
            v = r[c]
            if lab in NAME and v: put(tab, c, NAME[lab] + ' b', v, f.b[NAME[lab]]); put(tab, c, NAME[lab] + ' se', rows[i + 1][c], f.se[NAME[lab]])
            elif lab == 'R-squared': put(tab, c, 'R-squared, adjusted', v, f.attrs['r2a'])
            elif lab.startswith('Mean of'): put(tab, c, 'mean without checkpoints', v, f.attrs['mean'])
            elif lab.startswith('P-value') and v: put(tab, c, 'p, fixed against rotating', v, diff(f, 'fixed_on', 'rot_on')[2])
            elif lab == 'N': put(tab, c, 'rows', v, f.attrs['n'])
    return fit
s = m[m.deaths_dark.notna()]; O = ['accidents_day', 'deaths_day', 'accidents_dark', 'deaths_dark']; D = ['fixed_on', 'rot_on', 'team_on']; Q = [f'rot{f}_on' for f in (1, 2, 3)] + [f'fixed{f}_on' for f in (1, 2, 3)] + ['team_on']
f3 = compare('3', printed('Table3_AccidentsDinD_Monthly.csv'), [(y, ['on', 'team_on'], m) for y in ('accidents', 'deaths')] + [(y, ['on', 'team_on'], s) for y in ('accidents_dark', 'deaths_dark', 'accidents_day', 'deaths_day')])
f4 = compare('4', printed('Table4_AccidentsDinD_Monthly.csv'), [(y, D, s) for y in O] + [(y, ['fixed_on', 'fixed_after', 'rot_on', 'rot_after', 'team_on'], s) for y in ('accidents_dark', 'deaths_dark', 'serious_dark')])
compare('A2', printed('TableA2_AccidentsDinD_Monthly.csv'), [(y, Q, s) for y in O])
t = printed('TableA1_Pilot_Main_Seperate.csv'); h = [i for i, r in enumerate(t) if 'accidents_day' in r[1]]
compare('A1 pilot', t[h[0]:h[1]], [(y, D, s[s.month <= '2011-01']) for y in O]); compare('A1 main', t[h[1]:], [(y, D, s[s.month >= '2011-02']) for y in O])
t = printed('TableA5_SpilloverDinD_R1.csv'); h = [i for i, r in enumerate(t) if 'accidents_day' in r[1]]
compare('A5 all', t[h[0]:h[1]], [(y, ['on'] + SPILL[:3], s) for y in O]); compare('A5 by kind', t[h[1]:], [(y, ['fixed_on'] + SPILL[3:], s) for y in O])
R = pd.DataFrame(R); R.to_csv(os.path.join(OUT, 'match.csv'), index=False); print(R.groupby('table').match.value_counts()); print(len(R), (R.match == 'Exact').sum()); print(R[R.match != 'Exact'].to_string())
print(f4[2], f4[2].attrs['n']); f4[2].assign(column=3).to_csv(os.path.join(OUT, 'table4.csv')); f3[2].assign(column=3).to_csv(os.path.join(OUT, 'table3.csv'))
