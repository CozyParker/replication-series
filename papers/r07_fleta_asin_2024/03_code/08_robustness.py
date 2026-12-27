"""Robustness checks, run after the grade is recorded. All use Model 3 unless stated."""
import numpy as np, pandas as pd
import config as c
from mixedml import pvalue
from models import design, run
x = pd.read_parquet(c.CLEAN / "analysis.parquet"); rows = []


def mixed(name, d, X=None, y="LogPI", v="TypePPP10", note=""):
    X = design(d, 3) if X is None else X
    X = X.loc[:, X.nunique() > 1]
    t, r = run(d, X, y); e = t.set_index("variable").loc[v]
    rows.append((name, v, e.coef, e.se_country, e.p, e.se_project, r["N"], r["G"], note))


def within(a, g): return a - pd.DataFrame(a).groupby(g).transform("mean").to_numpy()


def fixed_effects(d, reps=9999):
    """Country fixed effects, country-clustered errors, and a wild cluster bootstrap p-value with the null imposed."""
    g = np.unique(d.country, return_inverse=True)[1]; G, N = g.max() + 1, len(d)
    X = within(design(d, 3).to_numpy(), g); y = within(d[["LogPI"]].to_numpy(), g)[:, 0]
    Z = X[:, 1:]; keep = np.abs(Z).max(0) > 1e-9; Z = Z[:, keep]
    P = np.linalg.pinv(Z); res = lambda a: a - Z @ (P @ a)
    xt, yt = res(X[:, 0]), res(y); D = xt @ xt; b = xt @ yt / D
    K = Z.shape[1] + 1; f = G / (G - 1) * (N - 1) / (N - K)
    se = np.sqrt(f * (np.bincount(g, xt * (yt - b * xt)) ** 2).sum()) / D
    rng = np.random.default_rng(c.SEED); W = rng.choice([-1., 1.], size=(reps, G)); T = np.empty(reps)
    for k in range(reps):
        u = res(yt * W[k][g]); bs = xt @ u / D
        T[k] = bs / (np.sqrt(f * (np.bincount(g, xt * (u - bs * xt)) ** 2).sum()) / D)
    rows.append(("1 Country fixed effects", "TypePPP10", b, se, pvalue(b, se), np.nan, N, G, f"wild cluster bootstrap p = {(np.abs(T) >= abs(b / se)).mean():.4f} ({reps} draws)"))


mixed("0 Headline", x)
fixed_effects(x)
top = x.country.value_counts().index
for k in top[:5]: mixed(f"2 Without {k}", x[x.country != k])
loo = {k: run(x[x.country != k], (lambda X: X.loc[:, X.nunique() > 1])(design(x[x.country != k], 3)))[0].set_index("variable").loc["TypePPP10"] for k in top}
L = pd.DataFrame(loo).T; L.index.name = "country_left_out"; L[["coef", "se_country", "p"]].to_csv(c.OUT / "leave_one_country_out.csv")
lo, hi = L.coef.astype(float).idxmin(), L.coef.astype(float).idxmax()
for k in (lo, hi): rows.append((f"2 Leave-one-out extreme: {k}", "TypePPP10", L.coef[k], L.se_country[k], L.p[k], L.se_project[k], np.nan, 72, f"{(L.p.astype(float) >= .05).sum()} of 73 runs have p of 0.05 or more"))
mixed("3 Without lease contracts", x[x.TypePPP10 != 2])
mixed("3 Without steps 2 to 4", x[x.TypePPP10 > 4])
mixed("3 Only BOT and BOO", x[x.TypePPP10.isin([7, 8])])
D = design(x, 3).drop(columns="TypePPP10")
names = {2: "Lease", 3: "ROT_RLT", 4: "ROT_RLT", 5: "BROT", 6: "BLT", 8: "BOO", 9: "Merchant"}
for v in dict.fromkeys(names.values()): D[v] = x.TypePPP10.map(names).eq(v).astype(float)
for v in dict.fromkeys(names.values()): mixed("4 Categories, against BOT", x, D, v=v)
x["LogInvestment"], x["LogShare"] = np.log(x.investment), np.log(x.share)
mixed("5 Outcome: log total investment", x, y="LogInvestment"); mixed("5 Outcome: log private share", x, y="LogShare")
mixed("6 Only capacity in megawatts", x[x.CapacityType == "MW"])
mixed("7 Model 13, any bank listed", x, design(x, 13), v="WB")
Y = design(x, 13).drop(columns="WB").assign(WB_named=x.WB_named.astype(float))
mixed("7 Model 13, World Bank Group named", x, Y, v="WB_named", note=f"{int(x.WB_named.sum())} projects"); mixed("7 Model 13, World Bank Group named", x, Y)
# Exploratory: added after check 2 showed that the result disappears without Brazil
brot, br = x.TypePPP10 == 5, x.country == "Brazil"
key = ["country", "Projectname"]
mixed("8 Exploratory: without Brazil's BROT rows", x[~(brot & br)])
ut = x[brot & br].groupby("Projectname").obs.transform("size") > 1  # utilities recorded in more than one year
mixed("8 Exploratory: without the repeated Brazilian utilities", x.drop(ut[ut].index), note=f"{ut.sum()} rows, {x.loc[ut[ut].index].Projectname.nunique()} utilities")
mixed("8 Exploratory: without all other BROT rows", x[~(brot & ~br)])
first = x.sort_values(["year", "obs"]).drop_duplicates(key)
mixed("8 Exploratory: one row per project name (first year)", first)
total = first.set_index(key).assign(inv=x.assign(v=x.share * x.investment).groupby(key).v.sum()).reset_index()
total["LogPI"] = np.log(total.inv)
mixed("8 Exploratory: one row per project name (investment summed)", total)
B = x[brot & br].groupby("Projectname").agg(rows=("obs", "size"), first_year=("year", "min"), last_year=("year", "max"), segment=("Segment", "first"))
B.sort_values("rows", ascending=False).to_csv(c.OUT / "brazil_brot_projects.csv")
R = pd.DataFrame(rows, columns=["check", "variable", "coef", "se_country", "p", "se_project", "N", "countries", "note"])
R.to_csv(c.OUT / "robustness.csv", index=False); print(R.round(4).to_string(index=False))
