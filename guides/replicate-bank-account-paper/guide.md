## Steps

### Get the paper and the data

The paper is in the [Journal of Public Economics](https://doi.org/10.1016/j.jpubeco.2023.104900), open access. In 17 villages in Chhattisgarh, half of the people in the study were offered a bank account, by lot. The study asks if food spending then follows the weekly wage less closely. The number to match is in Table 6, Panel A, column "All food": -0.05, with a standard error of 0.02. It is the difference between households with and without the offer.

Download the authors' package from [Harvard Dataverse](https://doi.org/10.7910/DVN/OQA5AL). It is one zip file of less than 1 MB (megabyte), free, with no account. You need three files from its folder `input`.

```python
import numpy as np, pandas as pd

read = lambda f: pd.read_stata(f, convert_categoricals=False)
weekly, homes, bank = read("survey_data_weekly.dta"), read("survey_data.dta"), read("administrative_data_full.dta")
print(len(weekly), len(homes))                        # 2685 204
```

### Make one row for each household and week

The week number is in the bank file, and the offer is in the household file. Bring both to the weekly interviews.

```python
key = ["hhn_long", "interview_date"]
d = weekly.merge(bank[key + ["week"]], on=key).merge(homes[["hhn_long", "account_new"]], on="hhn_long")
d = d.rename(columns={"hhn_long": "home", "account_new": "offered"})
```

### Match the number

The paper compares each household with itself over time, and takes out what is common to all households in a week. Amounts are on a scale that works like a logarithm but allows zero (the inverse hyperbolic sine).

```python
effects = pd.get_dummies(d[["home", "week"]].astype(int).astype(str), dtype=float).to_numpy()
def tie(wage, rows=slice(None)):
    food, w, t, e = (np.asarray(v, float)[rows] for v in (np.arcsinh(d["exp_food"]), np.arcsinh(wage), d["offered"], effects))
    X = np.column_stack([w, w * t]); clean = lambda v: v - e @ np.linalg.lstsq(e, v, rcond=None)[0]
    y, X = clean(food), clean(X); inv = np.linalg.inv(X.T @ X); b = inv @ X.T @ y
    s = pd.DataFrame(X * (y - X @ b)[:, None]).groupby(d["home"].to_numpy()[rows]).sum().to_numpy()
    se = np.sqrt(np.diag(inv @ s.T @ s @ inv))        # errors by household; without a small-sample factor
    return pd.DataFrame({"tie": b, "se": se}, index=["not offered", "difference"]).round(3)
print(tie(d["wage"]))                                 # 0.039, -0.052
```

| Tie between wage and food | Ours | Paper |
|---|---|---|
| Not offered an account | 0.039 (0.013) | 0.04 (0.01) |
| Difference with the offer | -0.052 (0.019) | -0.05 (0.02) |

Standard errors in brackets.

### Look at the values themselves

The number matches. Now ask what the wage is made of. The paper says that each interview paid 150 rupees. So split the weeks by whether there was an interview the week before.

```python
seen = set(zip(d["home"], d["week"]))
d["after"] = [(h, w - 1) in seen for h, w in zip(d["home"], d["week"])]      # was there an interview the week before?
print(d.groupby("after")["wage"].agg(weeks="size", lowest="min", none=lambda w: (w == 0).sum(), exactly_150=lambda w: (w == 150).sum()))
```

| | Weeks | Lowest wage | No wage | Exactly 150 |
|---|---|---|---|---|
| Interview the week before | 2,068 | 150 | 0 | 1,170 |
| No interview the week before | 617 | 0 | 321 | 6 |

After an interview, the wage is never below 150 rupees. Every week without a wage comes after a week without an interview. So the payment seems to be counted as wage. This is our reading. The files do not say it.

### Take the payment out and run it again

```python
print(tie(d["wage"] - 150 * d["after"]))              # 0.024, -0.011
print(tie(d["wage"], ~d["after"].to_numpy()))         # only weeks without a payment: 0.064, -0.067
```

| | Difference with the offer | Standard error |
|---|---|---|
| As in the paper | -0.052 | 0.019 |
| Payment taken out | -0.011 | 0.009 |
| Only weeks without a payment | -0.067 | 0.026 |

With the payment taken out, the difference is no longer clear over all weeks. In the weeks without a payment it is still there. That result is fragile: without the four weeks in which no food was bought, it is -0.034 and not significant. The published number follows from the files, and [we grade it Exact]({{url:method}}).

## What you need

- **Python** with pandas and numpy.
- **The full script:** [replicate.py](https://github.com/CozyParker/replication-series/blob/main/guides/replicate-bank-account-paper/replicate.py), which holds all the code on this page. It runs in a few seconds.

## Limits

- This does not prove the paper wrong. That the payment is in the wage is our reading, and the authors may know better.
- It does not show that accounts do not help. [Our replication]({{url:bank-account-food-wages}}) gives the points on both sides.
- The standard errors here leave out a small-sample factor. The effect is in the fourth decimal.
- The study covers 17 villages over half a year. The guide rebuilds one of its numbers.

## Sources

- Somville, V., Vandewalle, L. (2023), "Access to banking, savings and consumption smoothing in rural India", Journal of Public Economics 223: 104900. Licence: CC BY 4.0 (Creative Commons Attribution). https://doi.org/10.1016/j.jpubeco.2023.104900
- Somville, V., Vandewalle, L. (2023), replication files, Harvard Dataverse. Licence: CC0 1.0 (Creative Commons Zero, no rights reserved). https://doi.org/10.7910/DVN/OQA5AL

Claude, an AI (artificial intelligence) model, wrote the code and drafted this guide. No person has checked the numbers.
