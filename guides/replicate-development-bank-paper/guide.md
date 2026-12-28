## Steps

### Get the paper and the data

The [paper](https://doi.org/10.3390/su13158412) is free to read. Find the number to match first: Table 7, column a, "d_multi", 0.157, with 7,357 projects.

Then download two files:

- **Projects:** the World Bank's infrastructure projects in a public version on [Zenodo](https://zenodo.org/records/14786273). [Our guide to this file]({{url:world-bank-infrastructure-projects}}) explains its traps.
- **Country data:** the April 2021 edition of the IMF (International Monetary Fund) [World Economic Outlook](https://www.imf.org/en/Publications/WEO/weo-database/2021/April/download-entire-database), "By countries". The file ends in .xls, but it is plain text with tabs.

Write down what could be wrong before you see any result. Ours were repeated projects, the scale of the outcome, and projects in one country moving together.

### Build the projects

Keep projects from 1996 to 2020 that have an investment figure. A project has bank support when the support column names a bank.

```python
import numpy as np, pandas as pd, statsmodels.api as sm

d = pd.read_stata("Public-Private Partnership Database v2.dta")
bank = d["MultiLateralSupport"].astype(str).str.strip()
p = pd.DataFrame({
    "country": d["country"], "iso": d["countrycode"], "name": d["Projectname"].str.strip().str.lower(),
    "year": d["Financialclosureyear"].astype(int),
    "size": pd.to_numeric(d["TotalInvestment"], errors="coerce"),
    "bank": (~bank.isin(["No", "", "nan"])).astype(int),
})
p = p[p["year"].between(1996, 2020) & p["size"].notna()]
print(len(p), p["bank"].sum())                                   # 8186 1159
```

The paper has 8,161 projects and 1,167 with support. We have 8,186 and 1,159.

### Add the country data

Each project gets its country's figures from the year before.

```python
w = pd.read_csv("WEOApr2021all.xls", sep="\t", encoding="latin-1", dtype=str)
w = w.melt(["ISO", "WEO Subject Code"], [str(y) for y in range(1996, 2020)], "year", "value")
w["value"] = pd.to_numeric(w["value"].str.replace(",", ""), errors="coerce")
w = w.pivot_table(index=["ISO", "year"], columns="WEO Subject Code", values="value").reset_index()
w["year"] = w["year"].astype(int) + 1                            # last year's economy, this year's project
w["exchange"] = w["NGDP"] / w["NGDPD"]
w["ISO"] = w["ISO"].replace({"UVK": "XKX", "WBG": "PSE"})        # Kosovo, West Bank and Gaza
p = p.merge(w, left_on=["iso", "year"], right_on=["ISO", "year"], how="left")
```

Now keep the projects with complete data. We also drop projects below USD (United States Dollar) 1 million, because the paper's own table starts there.

```python
X = pd.DataFrame({"bank": p["bank"], "gdp": np.log(p["NGDPD"]), "income": np.log(p["NGDPDPC"]),
                  "inflation": p["PCPIPCH"], "exchange": np.log(p["exchange"]), "budget": p["GGXCNL_NGDP"]})
use = X.notna().all(axis=1) & (p["size"] >= 1)
p, X = p[use].reset_index(drop=True), X[use].reset_index(drop=True)
X = sm.add_constant(X.join(pd.get_dummies(p["year"], drop_first=True, dtype=float).add_prefix("y")))
print(len(p))                                                    # 7550
```

The paper has 7,357. Our 2.6% extra is a difference we report, not one we hide.

### Run the model both ways

The paper's equation puts project size in dollars. Its list of variables gives size in logs. So run both.

```python
def poisson(y, X, country):
    return sm.GLM(y, X, family=sm.families.Poisson()).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(country)[0]})
dollars, logs = poisson(p["size"], X, p["country"]), poisson(np.log(p["size"]), X, p["country"])
print(round(dollars.params["bank"], 3), round(logs.params["bank"], 3))      # 0.212 0.145
```

| Size measured in | Ours | Paper |
|---|---|---|
| Dollars | 0.212 | 0.157 |
| Logs | 0.145 | 0.157 |

To read the dollar version as a percentage, take exp(0.212) - 1, which is about 24%. The log version has no such reading.

### Stress it

Count each project once. Then remove each country's own average.

```python
once = p.sort_values("year", kind="stable").drop_duplicates(["country", "name"]).index
r = poisson(p.loc[once, "size"], X.loc[once], p.loc[once, "country"])
print(len(once), round(r.params["bank"], 3), round(r.pvalues["bank"], 3))   # 6652 0.255 0.042
own = X.join(pd.get_dummies(p["country"], drop_first=True, dtype=float))
r = poisson(p["size"], own, p["country"])
print(round(r.params["bank"], 3), round(r.pvalues["bank"], 3))              # 0.172 0.141
```

The gap survives the first check. In the second it is smaller and no longer significant at the 5% level.

### Say what it means

Write three things beside your number:

- **How close it is.** Ours has the same sign and is 35% higher in dollars. [We grade that Qualitative]({{url:method}}).
- **What it is not.** Banks may choose larger projects. A match does not show that banks make projects larger.
- **What differs.** Name every gap between your sample and the paper's.

## What you need

- **Python** with pandas, numpy and statsmodels.
- **Space:** about 75 MB (megabytes) for the two files.
- **The full script:** [replicate.py](https://github.com/CozyParker/replication-series/blob/main/guides/replicate-development-bank-paper/replicate.py), which holds all the code on this page.

## Why the paper's 0.157 may be in logs

[Our replication]({{url:development-banks-project-size}}) sets out the evidence. In short, the paper's results by sector match ours almost exactly on logs, and not on dollars. This is our inference. We have not asked the authors.

## Limits

- The guide rebuilds one column of one table.
- The project file is a later version than the one the authors used, so the counts differ slightly.
- Projects with an empty support field count as having no support.

## Sources

- Taguchi, H. and K. Yasumura (2021), "Financial Additionality of Multilateral Development Banks in Private Participation in Infrastructure Projects", Sustainability 13(15): 8412. https://doi.org/10.3390/su13158412. Licence: CC BY 4.0 (Creative Commons Attribution).
- Fernández-Olmos, M., J. Fleta-Asín, T. Gómez-Aguas, F. Muñoz and C. Sáenz-Royo (2025), "Improved database of public-private partnerships from World Bank with imputed economic, institutional and conflict data", version 2, Zenodo. https://doi.org/10.5281/zenodo.14786273. Licence: CC BY 4.0.
- International Monetary Fund, World Economic Outlook Database, April 2021.

Claude, an AI (artificial intelligence) model, wrote the code and drafted this guide. Varun Singoor approved it.
