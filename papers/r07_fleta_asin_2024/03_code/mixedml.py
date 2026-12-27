"""Random-intercept linear model by maximum likelihood, with cluster-robust standard errors.
y = X b + u_j + e. The variance ratio q = var(u)/var(e) is found by one-dimensional search; b and var(e) are profiled out."""
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import norm


def _parts(y, X, g, q):
    n = np.bincount(g)
    w = q / (1 + n * q)
    Sx = np.column_stack([np.bincount(g, X[:, k]) for k in range(X.shape[1])])
    Sy = np.bincount(g, y)
    A = X.T @ X - (Sx * w[:, None]).T @ Sx
    b = np.linalg.solve(A, X.T @ y - Sx.T @ (w * Sy))
    r = y - X @ b
    Sr = np.bincount(g, r)
    return n, w, Sx, A, b, r, Sr, r @ r - np.sum(w * Sr ** 2)


def _loglik(y, X, g, q, reml=False):
    n, w, Sx, A, b, r, Sr, rss = _parts(y, X, g, q)
    N, k = X.shape
    m = N - k if reml else N
    s2 = rss / m
    ll = -0.5 * (m * np.log(2 * np.pi * s2) + np.log(1 + n * q).sum() + m)
    return ll - 0.5 * np.linalg.slogdet(A)[1] if reml else ll


def fit(y, X, groups, reml=False):
    """X must include a constant. Returns coefficients, three kinds of standard error, and fit statistics."""
    y, X = np.asarray(y, float), np.asarray(X, float)
    g = np.unique(np.asarray(groups), return_inverse=True)[1]
    f = lambda lq: -_loglik(y, X, g, np.exp(lq), reml)
    grid = np.linspace(-12, 5, 60)
    c = grid[np.argmin([f(v) for v in grid])]
    lq = minimize_scalar(f, bounds=(c - .4, c + .4), method="bounded", options={"xatol": 1e-10}).x
    q = np.exp(lq)
    if _loglik(y, X, g, 0.0, reml) >= -f(lq):
        q = 0.0
    n, w, Sx, A, b, r, Sr, rss = _parts(y, X, g, q)
    N, k = X.shape
    s2 = rss / (N - k if reml else N)
    Ai, G = np.linalg.inv(A), len(n)
    Sxr = np.column_stack([np.bincount(g, X[:, j] * r) for j in range(k)])
    Uc = Sxr - (w * Sr)[:, None] * Sx                       # X_j' V_j^-1 r_j (times var e), by country
    Up = X * (r - (w * Sr)[g])[:, None]                     # same, by project
    V = {"country": Ai @ (Uc.T @ Uc) @ Ai * G / (G - 1), "country_nofactor": Ai @ (Uc.T @ Uc) @ Ai,
         "project": Ai @ (Up.T @ Up) @ Ai * N / (N - 1), "model": Ai * s2}
    return {"b": b, "V": V, "se": {m: np.sqrt(np.diag(v)) for m, v in V.items()}, "s2_e": s2, "s2_u": q * s2,
            "ll": _loglik(y, X, g, q, reml), "ll_ols": _loglik(y, X, g, 0.0, reml), "N": N, "G": G}


def full_country_cov(y, X, groups, b, s2_u, s2_e, h=1e-4):
    """Country-clustered sandwich over all parameters: b and both log standard deviations.
    fit() treats b separately from the variances; Stata's robust option uses the joint matrix. Numerical derivatives."""
    y, X = np.asarray(y, float), np.asarray(X, float)
    g = np.unique(np.asarray(groups), return_inverse=True)[1]
    n, k = np.bincount(g), X.shape[1]
    th, p, G = np.r_[b, np.log(s2_u) / 2, np.log(s2_e) / 2], k + 2, len(n)

    def ll(t):
        su, se, e = np.exp(2 * t[k]), np.exp(2 * t[k + 1]), y - X @ t[:k]
        S, Q, d = np.bincount(g, e), np.bincount(g, e * e), np.exp(2 * t[k + 1]) + n * np.exp(2 * t[k])
        return -.5 * (n * np.log(2 * np.pi) + (n - 1) * np.log(se) + np.log(d) + (Q - su / d * S * S) / se)
    I = np.eye(p) * h
    U = np.column_stack([(ll(th + i) - ll(th - i)) / (2 * h) for i in I])
    H = np.array([[(ll(th + i + j) - ll(th + i - j) - ll(th - i + j) + ll(th - i - j)).sum() / (4 * h * h) for j in I] for i in I])
    Hi = np.linalg.inv(-H)
    return (Hi @ (U.T @ U) @ Hi * G / (G - 1))[:k, :k]


def wald(b, V):
    return float(b @ np.linalg.solve(V, b))


def pvalue(b, se):
    return 2 * norm.sf(abs(b / se))


def stars(p):
    return "***" if p < .01 else "**" if p < .05 else "*" if p < .1 else ""
