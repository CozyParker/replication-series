"""Grade the headline (PROTOCOL section 4) and compare every other model with the paper.
The headline uses the standard error fixed in advance. The other models use the joint country-clustered one,
which was added after the headline run and reproduces the paper's t-statistics and Wald statistics."""
import pandas as pd
import config as c
from mixedml import stars, pvalue
E, F = pd.read_csv(c.OUT / "estimates.csv").fillna({"stars": "", "stars_joint": ""}), pd.read_csv(c.OUT / "estimates_fit.csv").set_index("model")
H = pd.read_csv(c.OUT / "headline.csv").set_index("variable").loc["TypePPP10"]
rows = []
for m, (v, b, t, lr, w, tab) in c.PAPER.items():
    e = E[(E.model == m) & (E.variable == v)].iloc[0]
    if m == c.HEADLINE: assert abs(e.coef - H.coef) < 1e-10, "headline run changed"
    ps, ms, ratio = stars(pvalue(b, b / t)), e.stars if m == c.HEADLINE else e.stars_joint, e.coef / b
    sign, sig = (e.coef > 0) == (b > 0), ps == ms
    grade = ("Exact" if abs(ratio - 1) <= .05 else "Close" if abs(ratio - 1) <= .25 else None) if sign and sig else None
    if grade is None: grade = "Qualitative" if sign and pvalue(e.coef, e.se_country) < .05 and pvalue(b, b / t) < .05 else ("Not significant in either" if sign and min(e.p, pvalue(b, b / t)) >= .05 else "Fail")
    rows.append(dict(spec=f"Model {m}", outcome="LogPI", paper_coef=b, paper_se=round(b / t, 4), paper_n=c.PAPER_N, my_coef=round(e.coef, 4),
                     my_se=round(e.se_country, 4), my_n=int(F.N[m]), sign_match=sign, sig_match=sig, ratio=round(ratio, 3), grade=grade, table_ref=tab,
                     note=f"{v}; paper t {t}, mine {e.t:.2f} (joint {e.t_joint:.2f}); LR test {lr} vs {F.lr_test[m]:.2f}; Wald {w} vs {F.wald_joint[m]:.2f}; project-level SE {e.se_project:.4f}"))
R = pd.DataFrame(rows)
R[R.spec == f"Model {c.HEADLINE}"].to_csv(c.ROOT / "05_comparison.csv", index=False)
R.to_csv(c.OUT / "all_models_comparison.csv", index=False)
M = E[E.model == 3].set_index("variable").coef
C = pd.DataFrame({"paper": c.PAPER_M3, "mine": M[list(c.PAPER_M3)].round(4)}); C.to_csv(c.OUT / "model3_controls_check.csv")
print("Model 3 controls within 0.001:", int(((C.paper - C.mine).abs() < .001).sum()), "of", len(C))
print(R.drop(columns=["outcome", "paper_n", "my_n", "table_ref"]).to_string(index=False))
