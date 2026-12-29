## Steps

### Get the paper and the data

The paper is in [International Studies Quarterly](https://academic.oup.com/isq/article/69/2/sqaf024/8108275), free to read. Find the number to match first: Table 2, column 1. It is -0.127, with a standard error of 0.021 and 7,726 country-years. Countries whose laws give the central bank more independence have lower inflation the next year. The author says that this comparison is not meant to test a cause.

Then open the author's page on [Harvard Dataverse](https://doi.org/10.7910/DVN/NWUUEY) and download `Replication_ISQ_2025` in its original format. It is free, needs no account and is 3 MB (megabytes).

```python
import numpy as np, pandas as pd
from scipy.stats import norm

d = pd.read_stata("Replication_ISQ_2025.dta", convert_categoricals=False).sort_values(["cowcode", "year"])
d["before"] = d.groupby("cowcode")["inf_ln"].shift().where(d.groupby("cowcode")["year"].diff() == 1)
d = d.dropna(subset=["inf_ln", "ldv", "before"])
print(len(d), d["cowcode"].nunique())                            # 7726 186
```

`ldv` is last year's independence score, from 0 to 1. `inf_ln` is the logarithm of inflation, and `before` is its value the year before.

### Fit the line

Explain this year's inflation with last year's score and last year's inflation. The paper uses a model with a separate random part for each country. In this file that part is estimated at zero, so a plain line gives the same answer.

```python
def fit(s, by_year=False):
    v = s[["inf_ln", "ldv", "before"]].astype(float)
    v = v - (v.groupby(s["year"]).transform("mean") if by_year else v.mean())
    y, X = v["inf_ln"].to_numpy(), v[["ldv", "before"]].to_numpy()
    B = np.linalg.inv(X.T @ X); b = B @ X.T @ y; e = y - X @ b
    k = 2 + (s["year"].nunique() if by_year else 1)
    se = np.sqrt((e @ e) / (len(y) - k) * B[0, 0])
    return f"{b[0]:.3f} {se:.3f} {2 * norm.sf(abs(b[0] / se)):.3f}"      # estimate, standard error, p-value
```

### Match the number

```python
print(fit(d))                                                    # -0.127 0.021 0.000
```

| Link between independence and inflation | Ours | Paper |
|---|---|---|
| Estimate | -0.127 | -0.127 |
| Standard error | 0.021 | 0.021 |
| Country-years | 7,726 | 7,726 |

This is the gap in the logarithm of inflation between the lowest and the highest score. It is not in percentage points.

### Look for odd values

Sort the column before you believe the result.

```python
print(d.nsmallest(3, "inf_ln")[["cname", "year", "inf_imp", "inf_ln"]].round(2).to_string(index=False))   # Iraq 1981: -25.30, -11.63
odd = (d["cname"] == "Iraq") & d["year"].isin([1981, 1982])
print(fit(d[~odd]))                                              # -0.097 0.017 0.000
```

The average is about 3.5. Iraq in 1981 is at -11.63. The reason is the logarithm: a negative number does not have one, so the file first adds 25.3 to every value. That is just above the lowest value, -25.3, which becomes almost zero. Its logarithm is then far below all the others. Without that value, in 1981 and as "last year" in 1982, the link shrinks by about a quarter.

### Remove the world's trend

Since the 1980s most countries made their central banks more independent, and in most of them inflation fell. The two may only share a trend. So take away each year's average, and compare countries within the same year.

```python
print(fit(d, by_year=True))                                      # -0.063 0.023 0.005
```

About half of the link is left. In both tests it gets smaller and does not go away. So the number follows from the file, and [we grade it Exact]({{url:method}}). A match is still the start of a check, not the end.

## What you need

- **Python** with pandas, numpy and scipy.
- **The full script:** [replicate.py](https://github.com/CozyParker/replication-series/blob/main/guides/replicate-central-bank-paper/replicate.py), which holds all the code on this page. It runs in a few seconds.

## Limits

- The standard errors here follow the paper. They treat the years of one country as separate evidence, which is too confident. [Our replication]({{url:central-bank-independence-inflation}}) counts them together: the last estimate is then -0.063 with a 95% interval from -0.113 to -0.014.
- When each country is also compared only with its own past, the link is larger, -0.161, but much less certain (-0.306 to -0.017). With measured consumer prices only, it passes by almost nothing (p = 0.048).
- None of this proves a cause. Countries may free the central bank just when they decide to fight inflation in other ways too.
- The guide rebuilds one column of one table. It does not check the scores against the laws.

## Sources

- Garriga, A. C. (2025), "Revisiting Central Bank Independence in the World: An Extended Dataset", International Studies Quarterly 69(2): sqaf024. https://academic.oup.com/isq/article/69/2/sqaf024/8108275
- Garriga, A. C. (2025), Replication Data for: Revisiting Central Bank Independence in the World: An Extended Dataset, Harvard Dataverse. Licence: CC0 1.0 (Creative Commons public domain dedication). https://doi.org/10.7910/DVN/NWUUEY. Most of the inflation figures in it come from the World Bank's World Development Indicators; some gaps are filled in.

Claude, an AI (artificial intelligence) model, wrote the code and drafted this guide. No person has checked the numbers.
