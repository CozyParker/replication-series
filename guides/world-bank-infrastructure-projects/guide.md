## Steps

### Download it

The improved version is free on [Zenodo](https://zenodo.org/records/14786273): a Stata file of 64 MB (megabytes) and a codebook that explains each column. You may use it if you credit the authors (licence CC BY 4.0, Creative Commons Attribution).

Load it in Python. The number columns are stored as text, so turn them into numbers first. "Not Available" becomes a missing value.

```python
import pandas as pd

d = pd.read_stata("Public-Private Partnership Database v2.dta", convert_categoricals=False)
d["country"] = d["country"].str.strip()
for col in ["TotalInvestment", "Capacity", "PercentPrivate"]:
    d[col] = pd.to_numeric(d[col], errors="coerce")
```

### Look for repeats

Count the rows that share a country and a project name. In this file, 706 projects take up 3,104 rows, and just over half of those rows are in Brazil and Argentina. The World Bank [records some large projects in each year they invest](https://ppi.worldbank.org/en/methodology/faq).

```python
rows = d.groupby(["country", "Projectname"]).size()
print(len(d), len(rows))                     # 10958 8560
print((rows > 1).sum(), rows[rows > 1].sum())  # 706 3104
```

{{chart}}

### One row per project

Add up the investment, because each row holds that year's amount. Do not add up the capacity. It is a running total, so take the latest row.

| CEMAT (Centrais Elétricas Matogrossenses), Brazil, 19 rows | Right | Wrong |
|---|---|---|
| Investment, 1997 to 2015 | All years added: USD (United States Dollar) 2,388 million | First row only: USD 354 million |
| Connections | Latest row: 1.3 million | All rows added: 15.9 million |

```python
projects = (d.sort_values("time")
    .groupby(["country", "Projectname"], as_index=False)
    .agg(rows=("obs", "size"),
         closure_year=("Financialclosureyear", "first"),
         investment=("TotalInvestment", lambda s: s.sum(min_count=1)),
         capacity=("Capacity", "last")))
```

If your question is about change over time, keep the yearly rows. Then allow for the same project appearing many times, for example by clustering standard errors by project.

### Choose the right year

The file has two year columns, and they differ in 2,444 rows.

| Column | Meaning | Use it for | Total investment for 1997 |
|---|---|---|---|
| `time` | Year of investment | Money by year | USD 82 billion |
| `Financialclosureyear` | Year the deal closed | Counting new deals | USD 115 billion |

```python
print(d.groupby("time")["TotalInvestment"].sum()[1997])                  # 82167.14
print(d.groupby("Financialclosureyear")["TotalInvestment"].sum()[1997])  # 114717.9957
```

### Count the gaps

Report how many rows you lose before you report a result.

| Column | Rows with no value | Share of 10,958 rows |
|---|---|---|
| Investment | 1,443 | 13% |
| Capacity | 2,209 | 20% |
| Award method | 4,628 | 42% |

```python
print(d[["TotalInvestment", "Capacity"]].isna().sum())  # 1443 2209
print((d["AwardMethod"] == "Not Available").sum())      # 4628
```

Then read the investment figure for what it is. It is mostly the amount promised when the deal closed, not the amount spent. It covers public and private money together, and it is [not adjusted for inflation](https://ppi.worldbank.org/en/methodology/faq).

## What is in the file

- **Projects:** infrastructure with private participation in 130 developing countries, dated 1900 to 2021. The sectors are energy, transport, water, solid waste, and ICT (information and communication technology).
- **Each row:** contract type, private share, investment, capacity, technology, status, and how the contract was awarded.
- **Added by the authors:** country codes and 49 economic, institutional and conflict variables.
- **India:** 1,236 rows and 1,128 projects.
- **Not in the file:** projects with no private role.

## Which version to use

This guide uses the improved version by Fernández-Olmos and co-authors (2025), built on the World Bank's PPI (Private Participation in Infrastructure) database. The World Bank also offers [its own full file for 1990 to 2024](https://ppi.worldbank.org/en/ppidata). Use that one for recent years. We have not tested it, so the counts on this page do not apply to it.

## Why it mattered in our work

In [our replication on contract risk]({{url:contract-risk-private-investment}}), 128 of 2,215 records were nine Brazilian utilities recorded again over the years. With them, one step up the risk scale goes with about 43% more private investment. Without them it is about 3%, and not statistically significant.

## Limits

- We treat rows with the same country and project name as one project. A project recorded under two names still counts twice.
- In 12 repeated projects, every recorded investment figure is the same. Adding those rows may count the same money twice.
- We checked the file for repeats, gaps and year columns. We did not check its figures against contracts.
- The World Bank says its data comes only from public sources and calls the investment figures [rough estimates](https://ppi.worldbank.org/methodology/ppi-methodology).

## Sources

- Fernández-Olmos, M., J. Fleta-Asín, T. Gómez-Aguas, F. Muñoz and C. Sáenz-Royo (2025), "Improved database of public-private partnerships from World Bank with imputed economic, institutional and conflict data", version 2, Zenodo, https://doi.org/10.5281/zenodo.14786273, and its codebook. Licence: CC BY 4.0.
- World Bank, [PPI methodology](https://ppi.worldbank.org/methodology/ppi-methodology) and [frequently asked questions](https://ppi.worldbank.org/en/methodology/faq).

Claude, an AI (artificial intelligence) model, ran the checks and drafted this guide. Varun Singoor approved it.
