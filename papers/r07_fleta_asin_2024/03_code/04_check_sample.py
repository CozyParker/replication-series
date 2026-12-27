"""Compare the sample with the paper's Table 2. Stops unless the sample is 2,215 projects in 73 countries."""
import pandas as pd
import config as c
x = pd.read_parquet(c.CLEAN / "analysis.parquet")
t = pd.DataFrame([(v, m, x[v].mean(), s, x[v].std()) for v, (m, s) in c.PAPER_T2.items()],
                 columns=["variable", "paper_mean", "my_mean", "paper_sd", "my_sd"])
t["match"] = ((t.paper_mean - t.my_mean).abs() < 2e-5) & ((t.paper_sd - t.my_sd).abs() < 2e-5)
t.to_csv(c.OUT / "table2_check.csv", index=False)
print(f"{len(x)} projects, {x.country.nunique()} countries; {t.match.sum()} of {len(t)} variables match. Not matching:", list(t[~t.match].variable))
assert (len(x), x.country.nunique()) == (c.PAPER_N, c.PAPER_COUNTRIES), "sample differs from the paper"
