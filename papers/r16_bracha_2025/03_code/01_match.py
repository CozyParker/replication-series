"""Every number in the authors' Tables 1, 2, 3, C.1 and C.2 against ours. The printed numbers are read from the TeX files in their package."""
import re
from sample import *

def printed(name):
    t = open(os.path.join(SRC, 'output', f'Table{name}.tex')).read()
    t = t[t.index('\\midrule'):t.index('bottomrule')]; t = re.sub(r'\\multi(row|column)\{\d+\}\{[^}]*\}\{\\[a-z]+(\[l\])?\{.*?\}\}', '', t); t = re.sub(r'\\sym\{\*+\}|\[-?\d+pt\]|\[[lr]\]|\{[\d.]+in\}', '', t)
    t = re.sub(r'\\(Rolling SD of )?12M|12-Month|SD of 12M', '', t).replace('--', '-')
    out = []
    for line in t.split('\\\\'):
        cells = line.split('&')[1:]
        if not cells: continue
        for i, c in enumerate(cells):
            m = re.search(r'\(?(-?[\d,]+\.?\d*)\)?', c)
            if m and re.fullmatch(r'[\s(]*-?[\d,]+\.?\d*[\s)]*(\\end.*)?', c.strip(), re.S): v = m.group(1).replace(',', ''); out.append((float(v), len(v.split('.')[1]) if '.' in v else 0))
    return out

R = []
def compare(tab, ours):
    """ours: list of (label, value) in the order of the printed table, read row by row."""
    p = printed(tab); assert len(p) == len(ours), (tab, len(p), len(ours), p[:12])
    for (v, dg), (lab, o) in zip(p, ours):
        R.append(dict(table=tab, what=lab, printed=v, ours=o, digits=dg, match='Exact' if abs(round(o, dg) - v) < 1e-9 or f'{o:.{dg}f}' == f'{v:.{dg}f}' else 'differs'))

def rows(cols, names, extra=()):
    """names: (row label, key per column or None)."""
    L = []
    for lab, keys in names:
        for part in ('b', 'se'):
            for j, (r, k) in enumerate(zip(cols, keys)):
                if k is not None: L.append((f'{lab}, {part}, column {j + 1}', float(r.loc[k, part])))
    for lab, key in (('adjusted R-squared', 'r2a'), ('observations', 'n')):
        for j, r in enumerate(cols): L.append((f'{lab}, column {j + 1}', float(r.attrs[key])))
    return L

# Table 1: weighted means, errors as for survey data
L = []; x = d.assign(e1=(d.px1 - d.f12).where(~d.px1.isin([-97, 96, 98]))); x['a1'] = x.e1.abs()
for c, lab in (('age', 'age'), ('income', 'household income'), ('female', 'woman'), ('college', 'college'), ('e1', 'error'), ('a1', 'absolute error')):
    q = x[x[c].notna()]; n = len(q); z = []; mu = []
    for g in (True, False):
        k = (q.up == g).values; w = q.wt.values * k; m = (w * q[c]).sum() / w.sum(); mu.append(m); z.append(w * (q[c].values - m) / w.sum())
    V = np.array([[(a * b).sum() for b in z] for a in z]) * np.array([[n1 / (n1 - 1) for n1 in (q.up.sum(), (~q.up).sum())]] * 2); from scipy import stats as st
    pv = 2 * st.t.sf(abs(mu[0] - mu[1]) / np.sqrt(V[0, 0] + V[1, 1] - 2 * V[0, 1]), n - 1)
    L += [(f'{lab}, same rate', mu[0]), (f'{lab}, others', mu[1]), (f'{lab}, p', pv), (f'{lab}, se, same rate', V[0, 0] ** .5), (f'{lab}, se, others', V[1, 1] ** .5)]
compare('1', L + [('observations, same rate', d.up.sum()), ('observations, others', (~d.up).sum())])

# Table 2
EA, EP = euro()
c1, _ = newey(s.dk, s[C]); c2, _ = dkraay(u.dk, u[Z], u.m, 12, u.wt); c3, _ = newey(EA.dk, EA[C])
D = pd.get_dummies(EP.k).astype(float).iloc[:, 1:]; c4, _ = dkraay(EP.dk, pd.concat([EP[C], D], axis=1), EP.m, 12, EP.w)
T2 = [c1, c2, c3, c4]; names = lambda n: [('inflation', ['inf'] * n), ('sd of inflation', ['sd'] * n), ('unemployment', ['ur'] * n), ('constant', ['const'] * n)]
compare('2', rows(T2, names(4)))

# Table 3
a, b, _ = stage1(s)
def two(A1, B1):
    n, k = len(A1), len(B1)
    return ([('lagged error', ['lag'] * n + [None] * k)] + [(f'{l} x lagged error', [f'{c}_lag'] * n + [None] * k) for l, c in (('inflation', 'inf'), ('sd', 'sd'), ('unemployment', 'ur'))]
            + [(l, [c] * (n + k)) for l, c in (('inflation', 'inf'), ('sd of inflation', 'sd'), ('unemployment', 'ur'), ('constant', 'const'))])
compare('3', rows([a, b], two([a], [b])))

# Tables C.1 and C.2
S = [s[s.err_med.abs() <= 2], s[~s.rec.astype(bool)], monthly(d, prime(d)).loc['1982-03':'2021-11'], monthly(d, ~prime(d) & d.birth.notna()).loc['1982-03':'2021-11']]
compare('C-1', rows([newey(q.dk, q[C])[0] for q in S], names(4)))
E = [stage1(q) for q in S]; compare('C-2', rows([e[0] for e in E] + [e[1] for e in E], two(E, E)))

R = pd.DataFrame(R); R.to_csv(os.path.join(OUT, 'match.csv'), index=False); print(pd.crosstab(R.table, R.match)); print(R[R.match != 'Exact'].to_string())
s[['dk', 'med', 'inf', 'sd', 'ur', 'n']].to_csv(os.path.join(os.environ.get('R16_WORK', '/tmp'), 'monthly.csv'))
for j, r in enumerate(T2): r.assign(column=j + 1).drop(index=[k for k in r.index if k in D]).to_csv(os.path.join(OUT, 'table2.csv'), mode='w' if j == 0 else 'a', header=j == 0)
