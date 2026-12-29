"""P3 and T8: 2,000 new draws of the lot."""
from multiprocessing import Pool
from perm import *
N = 2000; A, B = Lot('accidents_dark'), Lot('deaths_dark')
def stats(s): return np.concatenate([np.r_[A.fit(s)], np.r_[B.fit(s)], np.r_[A.fit(s, together=True)], np.r_[A.fit(s, True)], np.r_[A.fit(s, True, True)]])
def go(seed): r = np.random.default_rng(seed); return stats(A.draw(r))
if __name__ == '__main__':
    real = stats(np.arange(A.n))
    with Pool(4) as p: R = np.array(p.map(go, range(1, N + 1), chunksize=25))
    n3, n2 = ['fixed', 'rotating', 'team'], ['all checkpoints', 'team']; T1 = ['fixed x Z', 'rotating x Z'] + n3; T2 = ['all x Z'] + n2
    lab = [(f'P3 {o}', k, z) for o in ('accidents_dark', 'deaths_dark') for z in ('effect', 't') for k in n3] + [('P3 together, accidents_dark', k, z) for z in ('effect', 't') for k in n2] + [('T8 T1', k, z) for z in ('effect', 't') for k in T1] + [('T8 T2', k, z) for z in ('effect', 't') for k in T2]
    L = pd.DataFrame([dict(id=a, what=b, stat=c, real=real[i], share_as_large=(abs(R[:, i]) >= abs(real[i])).mean(), draws=N) for i, (a, b, c) in enumerate(lab)]); L.to_csv(os.path.join(OUT, 'draws.csv'), index=False); print(L.round(4).to_string())
