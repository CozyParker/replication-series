"""Table behind the chart on the website, taken from the result tables, and two counts for the text. Not new estimates."""
import pandas as pd
from data import *
c = pd.read_csv(OUT / "checks.csv").set_index("check")
r = {"Headline": "Headline, clustered by country", "Without Iraq 1981": "Without Iraq 1981: headline model", "Trend": "Headline plus year effects", "Own past": "Country and year effects",
     "Consumer prices": "Consumer prices only: country and year effects", "Since 2008": "Country and year effects, 2008 to 2022"}
pd.DataFrame([dict(check=k, variable="cbi", coef=c.b[v], se=c.se[v], p=c.p[v], N=int(c.n[v])) for k, v in r.items()]).to_csv(OUT / "site_estimates.csv", index=False, float_format="%.6g")
h = head(load()); m = lambda a, b, c, f: h[h.year.between(a, b)].groupby("cowcode")[c].agg(f)
x = pd.DataFrame(dict(a=m(1980, 1989, "cbi", "mean"), b=m(2010, 2019, "cbi", "mean"), c=m(1980, 1989, "inf_imp", "median"), e=m(2010, 2019, "inf_imp", "median"))).dropna()
q = pd.DataFrame([("countries with data in the 1980s and 2010s", len(x)), ("share with a higher average score", (x.b > x.a + 1e-9).mean()), ("share with lower median inflation", (x.e < x.c).mean())], columns=["item", "value"])
q.to_csv(OUT / "two_decades.csv", index=False, float_format="%.4g"); print(q)
