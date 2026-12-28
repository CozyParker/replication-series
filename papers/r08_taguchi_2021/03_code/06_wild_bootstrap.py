"""Wild cluster bootstrap for the OLS version (null imposed, clusters = countries). -> wild_bootstrap.csv"""
import numpy as np, pandas as pd
import config as c, models as m
B = 9999; rng = np.random.default_rng(20261228); x = pd.read_parquet(c.CLEAN / "analysis.parquet"); d = m.main_sample(x); out = []
for lab, s, k in (("Paper's sample", d, {}), ("One row per project", m.by_project(d), {}), ("Country fixed effects", d, {"fe": ("year", "country")})):
    s = s.reset_index(drop=True); D = m.design(s, **k); X = np.asarray(D, float); j = list(D.columns).index("mdb"); y = s.ln_inv.to_numpy()
    Z = np.delete(X, j, 1); res = lambda M, v: v - M @ np.linalg.lstsq(M, v, rcond=None)[0]
    xt, u, g = res(Z, X[:, j]), res(Z, y), pd.factorize(s.country)[0]; G = g.max() + 1; xx = xt @ xt; A = np.linalg.pinv(X.T @ X)
    ag = lambda M: np.stack([np.bincount(g, M[:, i], G) for i in range(M.shape[1])], 1)
    S, H, V = np.bincount(g, xt * u, G), ag(X * xt[:, None]), ag(X * u[:, None]); K = H @ A @ V.T
    def t(W): e = W * S - W @ K.T; return (W @ S) / np.sqrt((e ** 2).sum(1))
    t0 = t(np.ones((1, G)))[0]
    for w, v in (("Rademacher", [-1, 1]), ("Webb", [-1.5 ** .5, -1, -.5 ** .5, .5 ** .5, 1, 1.5 ** .5])):
        out.append((lab, w, (xt @ y) / xx, t0, (np.sum(np.abs(t(rng.choice(v, (B, G)))) >= abs(t0)) + 1) / (B + 1), G, B))
R = pd.DataFrame(out, columns=["sample", "weights", "coef", "t_country", "p_wild", "countries", "draws"]); R.to_csv(c.OUT / "wild_bootstrap.csv", index=False); print(R.to_string(index=False))
