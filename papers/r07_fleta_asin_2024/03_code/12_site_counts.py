"""Counts of project records by country, contract step and year, for the website's graphics.
Aggregates only; run after 03_merge_country.py. Output: 04_outputs/site_counts.csv"""
import pandas as pd
import config as c
x = pd.read_parquet(c.CLEAN / "analysis.parquet")
assert len(x) == c.PAPER_N and x.country.nunique() == c.PAPER_COUNTRIES
steps = {v: k for k, v in c.TYPE10.items()}
rows = [("country", k, n) for k, n in x.country.value_counts().items()]
rows += [("step", f"{i} {steps[i]}", int((x.TypePPP10 == i).sum())) for i in range(1, 11)]
rows += [("year", y, int((x.year == y).sum())) for y in range(c.YEARS[0], c.YEARS[1] + 1)]
d = pd.DataFrame(rows, columns=["group", "item", "records"])
assert (d.groupby("group").records.sum() == c.PAPER_N).all()
d.to_csv(c.OUT / "site_counts.csv", index=False)
