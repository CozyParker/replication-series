"""The planned checks P3 to P18. usage: python3 03_checks.py"""
from sample import *

DRAWS, SEED = 10000, 15
L = []
def log(i, what, b=np.nan, se=np.nan, p=np.nan, n=np.nan, note=''):
    L.append(dict(id=i, what=what, b=b, se=se, p=p, n=n, note=note))
def one(i, what, r, n, c='more', note=''):
    log(i, what, r.b[c], r.se[c], r.p[c], n, note)

base = {k: reg(x, extra=e) for k, x, e in (('no', never, None), ('yes', never, chosen(never, 'never')))}
for k in base:
    one('head', f'first job more flexible, never worked, chosen controls {k}', base[k], len(never))
    one('P2', f'first job equally or less flexible, never worked, chosen controls {k}', base[k], len(never), 'other')

# P3 randomisation test
def dealer(x, cols):
    """Fast redraws: returns a function that gives coefficients for a new round 1 lot."""
    Z = demean(np.column_stack([r2fe(x).values]), x.strata_control); Q, _ = np.linalg.qr(Z)
    y = demean(x.start2.values, x.strata_control); y = y - Q @ (Q.T @ y)
    s = pd.factorize(x.strata_control)[0]; pos = {k: i for i, k in enumerate(ORDER)}
    a = x.r1.map(pos).fillna(9).values.astype(int); b = x.r2.map(pos).values
    def f(rng):
        q = a[np.lexsort((rng.random(len(a)), s))]; new = np.empty_like(a); new[np.argsort(s, kind='stable')] = q
        m = ((new < b)).astype(float); o = ((new >= b) & (new < 9)).astype(float)
        X = {'more': m, 'other': o, 'step': m * (b - new - 1)}
        A = demean(np.column_stack([X[c] for c in cols]), s); A = A - Q @ (Q.T @ A)
        return np.linalg.lstsq(A, y, rcond=None)[0]
    return f

if __name__ == '__main__':
    rng = np.random.default_rng(SEED); f = dealer(never, ['more', 'other'])
    sim = np.array([f(rng) for _ in range(DRAWS)])
    log('P3', 'randomisation test, never worked', base['no'].b['more'], p=(np.abs(sim[:, 0]) >= abs(base['no'].b['more'])).mean(), n=len(never), note=f'{DRAWS} draws; middle 95% {np.percentile(sim[:, 0], 2.5):.4f} to {np.percentile(sim[:, 0], 97.5):.4f}')
    dd = base['no'].b['more'] - base['no'].b['other']
    log('P4', 'more flexible first minus the others, randomisation test', dd, p=(np.abs(sim[:, 0] - sim[:, 1]) >= abs(dd)).mean(), n=len(never))
    for k in base:
        b, se, p = contrast(base[k], {'more': 1, 'other': -1}); log('P4', f'more flexible first minus the others, chosen controls {k}', b, se, p, len(never))
    b, se, p = contrast(reg(g), {'more': 1, 'other': -1}); log('P4', 'the same, all women', b, se, p, len(g))

    # P5
    x = g.copy(); nv = x.never.astype(float)
    R = r2fe(x); Z = pd.concat([x[['more', 'other']], R], axis=1); W = Z.mul(nv, axis=0).add_suffix('_never')
    r = fit(x.start2, pd.concat([Z, W], axis=1), x.strata_control.astype(str) + x.never.astype(str)); one('P5', 'never worked minus had worked, everything split', r, len(x), 'more_never')
    r = fit(x.start2, pd.concat([Z, W[['more_never', 'other_never']], nv.rename('nv')], axis=1), x.strata_control); one('P5', 'never worked minus had worked, common other terms', r, len(x), 'more_never')

    # P6
    for nme, x in (('never worked', never), ('all women', g), ('had worked', worked)):
        y = x.assign(anyjob=(x.r1 != 'None').astype(float)); one('P6', f'any first offer, {nme}', reg(y, ['anyjob']), len(y), 'anyjob')

    # P7
    for k in ORDER[1:]:
        x = never[never.r2 == k]; one('P7', f'second job {k} only', fit(x.start2, x[['more', 'other']], x.strata_control), len(x))
    for k in ORDER:
        x = never[never.r2 != k]; one('P7', f'without second job {k}', reg(x), len(x))
    # P8
    s = [(k, reg(never[never.strata_control != k])) for k in sorted(never.strata_control.unique())]
    lo, hi = min(s, key=lambda t: t[1].b['more']), max(s, key=lambda t: t[1].b['more'])
    log('P8', 'without one stratum, lowest', lo[1].b['more'], lo[1].se['more'], lo[1].p['more']); log('P8', 'without one stratum, highest', hi[1].b['more'], hi[1].se['more'], hi[1].p['more'])
    log('P8', 'strata dropped one at a time', len(s), note=f"p above 0.05 in {sum(t[1].p['more'] > .05 for t in s)}; highest p {max(t[1].p['more'] for t in s):.3f}")
    # P9
    one('P9', 'fixed short list of controls', reg(never, extra=never[FIXED]), len(never))
    one('P9', 'standard errors HC3 (cautious in small groups)', reg(never, hc3=True), len(never))
    # P10
    one('P10', 'accepted the offer', reg(never, y='accept2'), len(never))
    dig = never[never.digital].copy()
    one('P10', 'digital second jobs, started', reg(dig), len(dig))
    for c in (10, 50, 100):
        dig[f't{c}'] = (dig.tasks2.fillna(0) >= c).astype(float); one('P10', f'digital second jobs, at least {c} tasks', reg(dig, y=f't{c}'), len(dig))
    # P11
    for nme, m in (('more flexible first', never.more == 1), ('equal or less', never.other == 1), ('no first offer', never.r1 == 'None')):
        log('P11', f'share without a round 2 record: {nme}', 1 - never.record2[m].mean(), n=int(m.sum()))
    one('P11', 'chance of having a record', reg(never.assign(rec=never.record2.astype(float)), y='rec'), len(never))
    x = never[never.record2]; one('P11', 'only women with a record', reg(x), len(x))
    # P12
    for nme, o in (('fixed hours and no children swapped', ['Flex', 'Child', 'Time', 'Timechild', 'Office']), ('no children and both limits swapped', ['Flex', 'Time', 'Timechild', 'Child', 'Office'])):
        one('P12', nme, reg(rows(never.copy(), o)), len(never))
    x = never[(never.r1 != 'Office') & (never.r2 != 'Office')]; one('P12', 'office left out', reg(x), len(x))
    # P13
    x = never[~never.upgraded]; one('P13', 'without upgraded women', reg(x), len(x))
    # P14
    one('P14', 'digital second jobs', reg(never[never.digital]), int(never.digital.sum())); one('P14', 'other second jobs', reg(never[~never.digital]), int((~never.digital).sum()))
    # P15
    for nme, x in (('all women', d), ('never worked', d[d.never])):
        y = pd.DataFrame({'any': (x.r1 != 'None').astype(float)}); log_n = len(x)
        one('P15', f'answered the last survey, any first offer minus none, {nme}', fit(x.endline.astype(float), y, x.strata_control), log_n, 'any', f"none: {x.endline[x.r1 == 'None'].mean():.3f}")
        Z = pd.DataFrame({k: (x.r1 == k).astype(float) for k in ORDER}); r = fit(x.endline.astype(float), Z, x.strata_control)
        for k in ORDER: one('P15', f'answered the last survey, {k} minus none, {nme}', r, log_n, k)
    # P16
    for c in FIXED:
        r = reg(never, y=c)
        one('P16', f'balance, {c}: more flexible first', r, len(never)); one('P16', f'balance, {c}: equal or less', r, len(never), 'other')
    # P17
    rw = reg(worked); ps = [base['no'].p['more'], base['no'].p['other'], rw.p['more'], rw.p['other']]
    for nme, q in zip(('never, more', 'never, equal or less', 'worked, more', 'worked, equal or less'), holm(ps)): log('P17', f'Holm over four: {nme}', p=q)
    # P18
    I = pd.DataFrame({f'{a}>{b}': ((never.r1 == a) & (never.r2 == b)).astype(float) for a in ORDER for b in ORDER}, index=never.index)
    r = fit(never.start2, pd.concat([I, r2fe(never)], axis=1), never.strata_control)
    up = [f'{a}>{b}' for i, a in enumerate(ORDER) for b in ORDER[i + 1:]]; rest = [c for c in I if c not in up]
    for nme, S in (('ten step-down pairs', up), ('fifteen others', rest)):
        for w, how in ((pd.Series(1 / len(S), S), 'equally'), (I[S].sum() / I[S].sum().sum(), 'by women')):
            b, se, p = contrast(r, w.to_dict()); log('P18', f'{nme}, weighted {how}', b, se, p, int(I[S].sum().sum()))

    L = pd.DataFrame(L); L.to_csv(os.path.join(OUT, 'checks.csv'), index=False)
    pd.set_option('display.width', 220, 'display.max_colwidth', 90); print(L.round(4).to_string())
