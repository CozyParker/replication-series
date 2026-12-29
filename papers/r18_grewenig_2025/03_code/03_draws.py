"""P3 and T8: 2,000 new draws of the lot."""
from data import *
d = build(); rng = np.random.default_rng(18); K = 2000; R = []
def setup(q, y, inter):
    C = np.column_stack([q[CX].values, np.ones(len(q))] + ([q.R.values] if inter else [])); U, s, _ = np.linalg.svd(C.astype(float), full_matrices=False); Q = U[:, s > 1e-8 * s[0]]; f = lambda M: M - Q @ (Q.T @ M); return f, f(q[y].values.astype(float)[:, None])[:, 0]
def fit(f, yr, X):
    X = f(X); A = np.linalg.inv(X.T @ X); b = A @ (X.T @ yr); u = yr - X @ b; V = A @ ((X * u[:, None]).T @ (X * u[:, None])) @ A; return b, b / np.sqrt(np.diag(V))
g = {'girls': (d.female == 1).values, 'boys': (d.female == 0).values}; tr = d.treat.values; Z = d.R.values; fe = d.female.values
J = {f'{s} {y}': (m, setup(d[m], y, False), lambda t, m: t[m][:, None], 0) for s, m in g.items() for y in ('own', 'gap')}
J['T1 girls, own hours, treated x risk'] = (g['girls'], setup(d[g['girls']], 'own', True), lambda t, m: np.column_stack([t[m] * Z[m], t[m]]), 0)
J['T2 all, own hours, treated x risk'] = (np.ones(len(d), bool), setup(d, 'own', True), lambda t, m: np.column_stack([t * Z, t, t * fe]), 0)
real = {k: fit(*v[1], v[2](tr, v[0])) for k, v in J.items()}; D = {k: [] for k in J}
for i in range(K):
    t = rng.permutation(tr)
    for k, v in J.items(): b, z = fit(*v[1], v[2](t, v[0])); D[k].append((b[0], z[0]))
for k in J: a = np.abs(np.array(D[k])); R.append(dict(what=k, b=real[k][0][0], t=real[k][1][0], share_b=(a[:, 0] >= abs(real[k][0][0])).mean(), share_t=(a[:, 1] >= abs(real[k][1][0])).mean(), draws=K))
R = pd.DataFrame(R); R.to_csv(os.path.join(OUT, 'draws.csv'), index=False); print(R.round(4).to_string())
