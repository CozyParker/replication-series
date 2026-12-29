"""The theory test T1 to T7: do small steps carry further than big ones?"""
import importlib
from sample import *
dealer = importlib.import_module('03_checks').dealer
DRAWS, SEED = 10000, 15
L = []
def log(i, what, r, c, n, note=''):
    L.append(dict(id=i, what=what, b=r.b[c], se=r.se[c], p=r.p[c], n=n, note=note))

def prep(x):
    x = x.copy(); x['step1'] = np.where(x.more == 1, x.step - 1, 0.0)
    for k in range(1, 5): x[f's{k}'] = ((x.more == 1) & (x.step == k)).astype(float)
    share = d.groupby('r1').start1.mean(); mean = x.r1[x.more == 1].map(share).mean()
    x['began'] = np.where(x.more == 1, x.r1.map(share) - mean, 0.0)
    return x
n, a, w = prep(never), prep(g), prep(worked)
C = ('more', 'other', 'step1')
t1 = reg(n, C); log('T1', 'one more step, never worked', t1, 'step1', len(n), f'smallest it could find: {2.8 * t1.se["step1"]:.3f}'); log('T1', 'one step only (the start of the line)', t1, 'more', len(n))
rng = np.random.default_rng(SEED); f = dealer(never, ['more', 'other', 'step'])
sim = np.array([f(rng)[2] for _ in range(DRAWS)])
L.append(dict(id='T2', what='randomisation test for one more step', b=t1.b['step1'], p=(np.abs(sim) >= abs(t1.b['step1'])).mean(), n=len(n), note=f'{DRAWS} draws'))
r = reg(n, ['s1', 's2', 's3', 's4', 'other'])
for k in range(1, 5): log('T3', f'{k} step(s) against no first offer', r, f's{k}', int(n[f's{k}'].sum()))
log('T4', 'one more step, all women', reg(a, C), 'step1', len(a)); log('T4', 'one more step, had worked', reg(w, C), 'step1', len(w))
log('T5', 'rival view: share who started the first job, whole range 0 to 1', reg(n, ('more', 'other', 'began')), 'began', len(n))
for k in ORDER[1:]: log('T6', f'without second job {k}', reg(n[n.r2 != k], C), 'step1', int((n.r2 != k).sum()))
log('T7', 'one more step, chosen controls', reg(n, C, extra=chosen(never, 'never')), 'step1', len(n))
L = pd.DataFrame(L); L.to_csv(os.path.join(OUT, 'theory.csv'), index=False)
pd.set_option('display.width', 200, 'display.max_colwidth', 80); print(L.round(4).to_string())
