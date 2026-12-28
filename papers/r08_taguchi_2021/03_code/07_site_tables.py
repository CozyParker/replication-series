"""Aggregate tables for the comparison and the website. -> 05_comparison.csv, site_estimates.csv, site_sizes.csv, site_leave_one_out.csv"""
import pandas as pd
import config as c, models as m
r = pd.read_csv(c.OUT / "robustness.csv"); r["se_country"] = r.coef / r.t_country; r["se_robust"] = r.coef / r.t_robust
S = "Paper's sample"; at = lambda k, v: r[(r.check == k) & (r.model == v)].iloc[0]
rows = []
for spec, model, P, tab, note in (("Poisson model, size in dollars (the paper's equation 2)", "PPML on dollars", c.PAPER_PPML, "Table 7, column a", "headline"),
                                  ("Poisson model, size in logs", "PPML on logs", c.PAPER_PPML, "Table 7, column a", "the version the published numbers fit best"),
                                  ("Least squares, size in logs", "OLS on logs", c.PAPER_OLS, "Table 6, column a", "")):
    a = at(S, model); b, t = P["mdb"]; k = a.coef / b; sig = abs(a.t_robust) > 1.96
    g = "Fail" if k <= 0 or not sig else "Exact" if abs(k - 1) <= .05 else "Close" if abs(k - 1) <= .25 else "Qualitative"
    rows.append((spec, "investment", b, round(b / t, 4), c.PAPER_N, round(a.coef, 4), round(a.se_robust, 4), int(a.N), k > 0, sig, round(k, 3), g, tab, f"{note}; paper t {t}, ours {a.t_robust:.2f} robust and {a.t_country:.2f} by country".lstrip("; ")))
pd.DataFrame(rows, columns="spec outcome paper_coef paper_se paper_n my_coef my_se my_n sign_match sig_match ratio grade table_ref note".split()).to_csv(c.ROOT / "05_comparison.csv", index=False)
keep = [("Headline", S, "PPML on dollars"), ("On logs", S, "PPML on logs"), ("One row per project", "One row per project (first year)", "PPML on dollars"),
        ("Country averages removed", "Country fixed effects", "PPML on dollars"), ("Without Brazil", "Without Brazil", "PPML on dollars")]
e = pd.DataFrame([(k, "mdb", a.coef, a.se_country, a.p_country, a.N) for k, l, v in keep for a in [at(l, v)]], columns="check variable coef se_country p N".split())
e.to_csv(c.OUT / "site_estimates.csv", index=False)
d = m.main_sample(pd.read_parquet(c.CLEAN / "analysis.parquet"))
z = d.groupby("mdb").inv.agg(["median", "mean", "size"]).round(1); z.to_csv(c.OUT / "site_sizes.csv")
l = pd.read_csv(c.OUT / "leave_one_country_out.csv"); l = l[(l["rows"] == "all rows") & (l.model == "PPML on dollars")]; n = d.country.value_counts()
l = l.assign(records=l.dropped.map(n)).sort_values("records", ascending=False, kind="stable")[["dropped", "coef", "p_country", "records"]].rename(columns={"dropped": "country_left_out", "p_country": "p"})
l.to_csv(c.OUT / "site_leave_one_out.csv", index=False)
print(e.round(3).to_string(index=False)); print(z); print(len(l), l.coef.min(), l.coef.max(), (l.p < .05).sum())
