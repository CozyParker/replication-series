"""Build the design matrix of each model and fit it."""
import numpy as np, pandas as pd
import config as c
from mixedml import fit, full_country_cov, wald, pvalue, stars


def design(x, m):
    """Regressors of model m. Models 14 to 23 add TypePPP10 x factor, mean-centring the non-indicator variables."""
    if m in c.MODELS:
        return x[c.MODELS[m]].astype(float)
    f, X = c.INTERACT[m], x[c.MODELS[13]].astype(float).copy()
    X["TypePPP10"] -= X.TypePPP10.mean()
    if f in c.CONTINUOUS: X[f] -= X[f].mean()
    X.insert(1, "Interaction", X.TypePPP10 * X[f])
    return X


def run(x, X, y="LogPI", reml=False, joint=False):
    X = X.assign(const=1.0)
    r = fit(x[y], X, x.country, reml)
    t = pd.DataFrame({"variable": X.columns, "coef": r["b"], "se_country": r["se"]["country"], "se_project": r["se"]["project"],
                      "se_model": r["se"]["model"], "se_country_nofactor": r["se"]["country_nofactor"]})
    t["t"], t["p"] = t.coef / t.se_country, pvalue(t.coef, t.se_country)
    t["stars"] = t.p.map(stars)
    if joint:  # added after the headline run, as a diagnosis of small t-statistic gaps
        VJ = full_country_cov(x[y], X, x.country, r["b"], r["s2_u"], r["s2_e"])
        t["se_country_joint"] = np.sqrt(np.diag(VJ))
        t["t_joint"], t["stars_joint"] = t.coef / t.se_country_joint, pvalue(t.coef, t.se_country_joint)
        t["stars_joint"] = t.stars_joint.map(stars)
    k = [i for i, v in enumerate(X.columns) if v != "const"]
    r["wald"] = wald(r["b"][k], r["V"]["country"][np.ix_(k, k)])
    if joint: r["wald_joint"] = wald(r["b"][k], VJ[np.ix_(k, k)])
    r["lr"] = 2 * (r["ll"] - r["ll_ols"])
    return t, r
