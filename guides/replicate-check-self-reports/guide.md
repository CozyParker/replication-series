## Steps

### Get the paper and the data

The paper is in the Economic Journal. A free version from 2022 is at the [Institute of Labor Economics](https://docs.iza.org/dp15076.pdf). The authors worked with 100 rural schools in Zambia. A lot decided which schools got bicycles for girls who live far away.

Download the package from [Zenodo](https://zenodo.org/records/18021273). It is one zip file of 20.3 MB (megabytes), free, with no account. You need one file: `WBR_Zambia.dta`, in the folder data/clean. It has one row per girl and no names. It holds answers of single girls about their lives, so keep it on your own computer.

```python
import re, numpy as np, pandas as pd, statsmodels.formula.api as smf
d = pd.read_stata("WBR_Zambia.dta", convert_categoricals=False)
d = d.dropna(subset=["base_emis_code", "treatment"])
d["bike"] = d.treatment
d["weight"] = d.w_sampling_e
print(len(d), "girls in", d.base_emis_code.nunique(), "schools")
```

It prints 2,467 girls in 100 schools.

### Match the paper's number

Each girl said how many days of school she missed in the past week. The lot was drawn by school, so the errors go by school, too. Girls who had to be looked for outside their school count about double, because only one in two of them was followed up.

```python
def effect(rows, formula, name="bike"):
    s = rows.dropna(subset=[c for c in re.findall(r"\w+", formula) if c in d])
    fit = smf.wls(formula, s, weights=s.weight).fit(cov_type="cluster", cov_kwds={"groups": s.base_emis_code})
    low, high = fit.conf_int().loc[name]
    print(f"{formula}: {fit.params[name]:.2f}, from {low:.2f} to {high:.2f}, {len(s)} girls")
effect(d, "missdays ~ bike + base_days_absent")
```

It prints -0.29, from -0.45 to -0.12. That is the paper's Table 4, column 1. The script counts 1,952 girls, as the paper does.

### Count who gave no answer

```python
d["answered"] = d.missdays.notna()
for b, s in d.groupby("bike"):
    print("bicycle" if b else "no bicycle", f"{np.average(s.answered, weights=s.weight):.0%} have an answer")
```

84% of the girls without bicycles have an answer, and 89% of the girls with them. Girls who had left school have none. If the missing girls missed many days, the comparison is not quite fair. The size of the gap tells you how much to worry. Here it is 5 points. The authors check this, too: with bounds they get 0.43 and 0.28 days. Their lower bound takes out nobody here, because most answers are zero. A stricter one, which we added, gives 0.22 days.

### Ask a second source

A girl with a new bicycle may wish to look diligent. The authors also use the schools' own records.

```python
effect(d, "TotalDaysMissedT12019 ~ bike + C(base_grade)")
```

It prints -3.77 days in one term of 2019, from -5.59 to -1.94. The records point the same way. They have gaps, too: 1,644 of the 2,467 girls have one, and 1,521 of them count here. The others have weight zero, because they were not in the second survey. Schools with bicycles have a record for more girls, 71 in 100 against 63. And school staff kept the records, who know which school has bicycles. So a second source needs the same questions as the first: who wrote it, and who is missing?

### Turn the questions round, and avoid the trap

The file marks whether a girl was asked about absence before or after the questions on bicycles.

```python
d["absence_first"] = d.beforebikes
effect(d[d.absence_first == 1], "missdays ~ bike + base_days_absent")
effect(d[d.absence_first == 0], "missdays ~ bike + base_days_absent")
effect(d, "missdays ~ bike * absence_first + base_days_absent", "bike:absence_first")
```

| Asked first | Effect of the bicycle, days a week |
|---|---|
| Absence | -0.20 (-0.39 to -0.01) |
| Bicycles | -0.38 (-0.61 to -0.16) |
| The difference | 0.18 (-0.07 to 0.44) |

It is tempting to say: talk about bicycles first, and girls claim more. But two results that look different can be chance. The last line tests the difference itself, and its interval holds zero. So we cannot say that the order matters. We also cannot rule it out.

## What you need

- **Python** with pandas, numpy and statsmodels.
- **The full script:** [replicate.py](https://github.com/CozyParker/replication-series/blob/main/guides/replicate-check-self-reports/replicate.py), which holds all the code on this page. It runs in a few seconds.

## Limits

- This is one study in three rural districts of one province.
- The authors' errors also use the districts. The script leaves that out; the intervals are nearly the same.
- A second source is not always better. The records come from the schools, cover fewer girls, and speak of a later time.
- We found the mark for the order of the questions in the file. We did not see it in the working paper, but we did not read all of it.
- [Our replication]({{url:does-a-bicycle-get-girls-to-school}}) says more on the study. [We grade the main number Exact]({{url:method}}), which is about the match only.

## Sources

- Fiala, N., Garcia-Hernandez, A., Narula, K. and Prakash, N., "Wheels of Change: Transforming Girls' Lives with Bicycles", Economic Journal. We read the working paper: Institute of Labor Economics, discussion paper 15076, 2022, not in full.
- The same authors, replication package, Zenodo, CC BY 4.0 (Creative Commons Attribution). https://zenodo.org/records/18021273.

Claude, an AI (artificial intelligence) model, wrote the code and drafted this guide. No person has checked the numbers.
