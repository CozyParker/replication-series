"""Looks added after the results were seen: saying yes to the second job against starting it."""
import importlib
from sample import *
from scipy import stats
dealer = importlib.import_module('03_checks').dealer
L = []
def log(i, what, b=np.nan, se=np.nan, p=np.nan, n=np.nan, note=''):
    L.append(dict(id=i, what=what, b=b, se=se, p=p, n=n, note=note))
def one(i, what, r, n, c='more', note=''):
    log(i, what, r.b[c], r.se[c], r.p[c], n, note)

g['fell'] = g.accept2 - g.start2                    # said yes, did not start
never, worked = g[g.never], g[~g.never]
G = (('never worked', never, 'never'), ('all women', g, 'all'), ('had worked', worked, 'worked'))
for nme, x, key in G:
    e = chosen(x, key)
    for y, lab in (('start2', 'started'), ('accept2', 'said yes'), ('fell', 'said yes, did not start')):
        r = reg(x, y=y); one('A1', f'{lab}, {nme}', r, len(x)); one('A1', f'{lab}, {nme}, equal or less flexible first', r, len(x), 'other')
        r = reg(x, extra=e, y=y); one('A2', f'{lab}, {nme}, chosen controls', r, len(x)); one('A2', f'{lab}, {nme}, equal or less flexible first, chosen controls', r, len(x), 'other')
# new draws of the first lot, for each outcome, women who never worked
rng = np.random.default_rng(15)
for y, lab in (('accept2', 'said yes'), ('fell', 'said yes, did not start')):
    x = never.assign(start2=never[y]); f = dealer(x, ['more', 'other']); b = reg(x).b['more']
    sim = np.array([f(rng)[0] for _ in range(10000)]); log('A3', f'randomisation test, {lab}, never worked', b, p=(np.abs(sim) >= abs(b)).mean(), n=len(x))
# plain shares, round 2
grp = np.where(never.more == 1, 'more flexible first', np.where(never.other == 1, 'equal or less', 'no first offer'))
for k in ('more flexible first', 'equal or less', 'no first offer'):
    m = never[grp == k]
    for y in ('accept2', 'start2'): log('A4', f'plain share, {y}, {k}', m[y].mean(), n=len(m))
# only second jobs that are not fully flexible: the only ones where a step down is possible
s = never[never.r2 != 'Flex']
for y in ('start2', 'accept2', 'fell'): one('A5', f'{y}, second job not fully flexible', reg(s, y=y), len(s))
grp = np.where(s.more == 1, 'more flexible first', np.where(s.other == 1, 'equal or less', 'no first offer'))
for k in ('more flexible first', 'equal or less', 'no first offer'):
    m = s[grp == k]
    for y in ('accept2', 'start2'): log('A5', f'plain share, {y}, second job not fully flexible, {k}', m[y].mean(), n=len(m))
# among women who said yes (not a random group)
x = never[never.accept2 == 1]; one('A6', 'started, only women who said yes', reg(x), len(x))
# records
for k in ORDER: log('A7', f'share with a round 2 record, second job {k}, all women', g.record2[g.r2 == k].mean(), n=int((g.r2 == k).sum()))
log('A7', 'women without a round 2 record, all women', (~g.record2).sum(), n=len(g)); log('A7', 'women without a round 2 record, never worked', (~never.record2).sum(), n=len(never))
x = never[never.record2]; one('A7', 'said yes, only women with a record', reg(x, y='accept2'), len(x))
# how many of the group began the first job
m = never[never.more == 1]; log('A8', 'began the first job, more flexible first', m.start1.mean(), n=len(m))
m = never[never.other == 1]; log('A8', 'began the first job, equal or less', m.start1.mean(), n=len(m))
log('A8', 'first job not known', never.start1.isna().sum(), n=len(never))
# does the effect differ by second job?
pr = pd.DataFrame({f'm_{k}': never.more * (never.r2 == k) for k in ORDER[1:]}); r = fit(never.start2, pd.concat([pr, never[['other']], r2fe(never)], axis=1), never.strata_control)
c = list(pr); K = np.array([[1, -1, 0, 0], [1, 0, -1, 0], [1, 0, 0, -1]]); b = K @ r.b[c].values; V = K @ r.attrs['V'].loc[c, c].values @ K.T
log('A9', 'are the four effects by second job equal?', p=stats.f.sf(b @ np.linalg.solve(V, b) / 3, 3, r.attrs['df']), n=len(never))
# is it the app that a woman already knows? digital second jobs against the others
for k, lab in ((True, 'digital second jobs'), (False, 'other second jobs')):
    x = never[never.digital == k]
    for y in ('accept2', 'fell'): one('A10', f'{y}, {lab}', reg(x, y=y), len(x))
# asked for by the audit: a step down against women with another first job, and any first offer against none
for nme, x, key in G:
    for e, lab2 in ((None, ''), (chosen(x, key), ', chosen controls')):
        for y, lab in (('start2', 'started'), ('accept2', 'said yes'), ('fell', 'said yes, did not start')):
            b, se, p = contrast(reg(x, extra=e, y=y), {'more': 1, 'other': -1}); log('A11', f'{lab}, more flexible first minus other first job, {nme}{lab2}', b, se, p, len(x))
            z = x.assign(anyjob=(x.r1 != 'None').astype(float)); one('A11', f'{lab}, any first offer, {nme}{lab2}', reg(z, ['anyjob'], extra=e, y=y), len(z), 'anyjob')
L = pd.DataFrame(L); L.to_csv(os.path.join(OUT, 'added_later.csv'), index=False)
pd.set_option('display.width', 200, 'display.max_colwidth', 90); print(L.round(4).to_string())
