"""Checks the saved outputs against the numbers quoted in the write-up and theory file. Run: python3 tests/test_all.py"""
import hashlib, pathlib
import pandas as pd
R = pathlib.Path(__file__).resolve().parents[1]; O = R / "04_outputs"
rob, th, r, loo, wb = (pd.read_csv(O / f) for f in ("robustness.csv", "theory_tests.csv", "r_check.csv", "theory_loo.csv", "wild_bootstrap.csv"))
g = lambda c, m, v: rob[(rob.check == c) & (rob.model == m)][v].item()
t = lambda a, s, v: th[(th.test == a) & (th["sample"] == s)][v].item()
S, D, L, Q = "Paper's sample", "PPML on dollars", "PPML on logs", "OLS on logs"
def test_match(): assert [round(g(S, m, "coef"), 3) for m in (Q, L, D)] == [.646, .145, .212] and g(S, D, "N") == 7550
def test_r_agrees():
    for m in (Q, L, D): assert abs(r[r.model == m]["coef"].item() - g(S, m, "coef")) < 1e-6
def test_grade():
    k = g(S, D, "coef") / .157; assert k > 1.25 and g(S, D, "t_robust") > 1.96
def test_dollar_gap():
    assert round(g(S, D, "percent_larger")) == 24 and round(g("One row per project (first year)", D, "percent_larger")) == 29 and round(g(S, Q, "percent_larger")) == 91
    assert round(g(S, D, "p_country"), 2) == .05 and round(g("Country fixed effects", D, "p_country"), 2) == .14
def test_theory():
    s = "one row per project"; assert t("T1", s, "coef") > 0 and t("T1", s, "p") < .05 and t("T2", s, "p") > .05 and t("T5", s + ", without China", "p") > .05
    assert loo.iloc[0].dropped == "China" and round(loo.iloc[0].coef, 3) == .015
def test_bootstrap(): assert (wb.p_wild < .001).all()
def test_log_check():
    q = pd.read_csv(O / "log_check.csv"); a = pd.read_csv(O / "sample_alternative.csv").set_index("model")
    assert ((q.ours_logs / q.paper_coef - 1).abs() < .05).all() and ((q.ours_dollars / q.paper_coef - 1).abs() > .25).all()
    assert (a.N == 7306).all() and round(a["coef"]["PPML on dollars"], 3) == .217
def test_leave_one_out():
    l = pd.read_csv(O / "site_leave_one_out.csv"); assert len(l) == 120 and (l.p > .05).sum() == 73 and round(l[l.country_left_out == "Brazil"].p.item(), 2) == .16
def test_plan_unchanged(): assert hashlib.sha256((R / "07_theory_plan.md").read_bytes()).hexdigest() == (O / "theory_plan_sha256.txt").read_text().split()[0]
if __name__ == "__main__":
    F = [v for k, v in dict(globals()).items() if k.startswith("test_")]; [f() for f in F]; print(len(F), "tests passed")
