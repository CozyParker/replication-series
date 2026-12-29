## Steps

### Get the paper and the data

The paper is in the [Review of Economic Studies](https://doi.org/10.1093/restud/rdae063). Each month a survey asks people in the United States how prices will change. Some say "at the same rate" as now. They are then asked for the rate, and some cannot name one. The study compares the share who cannot name it with inflation, over 477 months.

The number to match is in Table 2, column 1: one more point of inflation goes with 0.96 points fewer who cannot name the rate.

Download the authors' package from [Zenodo](https://doi.org/10.5281/zenodo.10652207). It is one zip file of 59 MB (megabytes), free, with no account. You need one small file from its folder `data_clean`. It has one row for each month and no answers of single people.

```python
import numpy as np, pandas as pd

d = pd.read_stata("us_reg_data_baseline.dta").sort_values("date").reset_index(drop=True)
d = d.rename(columns={"sharedk": "cannot_say", "inflation_yearly": "inflation",
                      "inflation_yearly_sd": "swings", "us_ur": "unemployment"})
d = d[["date", "cannot_say", "inflation", "swings", "unemployment"]].astype({"cannot_say": float})
print(len(d), d["date"].min().date(), d["date"].max().date())      # 477 1982-03-01 2021-11-01
```

"Swings" is how much inflation moved in the past year.

### Match the number

This is a regression of the share on inflation, swings and unemployment. Months close in time are alike, so the standard error allows for links over 12 months (the Newey-West method).

```python
def link(x, extra=()):
    x = x.dropna(); y = x["cannot_say"].to_numpy(float); n = len(x)
    X = np.column_stack([x[["inflation", "swings", "unemployment", *extra]], np.ones(n)]).astype(float)
    inv = np.linalg.inv(X.T @ X); b = inv @ X.T @ y; s = X * (y - X @ b)[:, None]
    mid = s.T @ s                                                  # months close in time are alike: 12 lags
    for j in range(1, 13):
        g = s[j:].T @ s[:-j]; mid += (1 - j / 13) * (g + g.T)
    return b[0], np.sqrt((inv @ mid @ inv)[0, 0] * n / (n - X.shape[1]))
def show(name, r): print(f"{name}: {r[0]:.2f} ({r[1]:.2f}), 95% interval {r[0] - 1.96 * r[1]:.2f} to {r[0] + 1.96 * r[1]:.2f}")
show("as in the paper", link(d))                                   # -0.96 (0.27)
```

Ours is -0.96 (0.27), and the paper has -0.958 (0.265). Standard errors in brackets.

### Look at both series over time

```python
decade = d["date"].dt.year // 10 * 10
print(d.groupby(decade)[["inflation", "cannot_say"]].mean().round(1))
```

| Years | Inflation, % | Cannot name the rate, % |
|---|---|---|
| 1982 to 1989 | 3.8 | 6.1 |
| 1990s | 3.0 | 10.0 |
| 2000s | 2.5 | 13.9 |
| 2010s | 1.8 | 11.6 |
| 2020 and 2021 | 2.7 | 11.6 |

From the 1980s to the 2000s inflation fell, and the share rose. One slow change like this can make a strong link over the whole period.

### Take out the slow change

Do it in two ways. First add time to the regression, as a straight line and as a curve. Then use changes over 12 months in place of levels.

```python
d["time"] = np.arange(len(d)) / 120
d["time2"] = d["time"] ** 2
show("with a straight trend", link(d, ["time"]))                   # -0.44 (0.29)
show("with a curved trend", link(d, ["time", "time2"]))            # 0.01 (0.30)
c = ["cannot_say", "inflation", "swings", "unemployment"]
show("changes over 12 months", link(d[c].diff(12)))                # 0.17 (0.22)
```

| One more point of inflation | Points | 95% interval |
|---|---|---|
| As in the paper | -0.96 | -1.48 to -0.44 |
| With a straight trend | -0.44 | -1.02 to 0.14 |
| With a curved trend | 0.01 | -0.58 to 0.59 |
| Changes over 12 months | 0.17 | -0.27 to 0.60 |

With a straight trend the link is half as large and not clear. With a curve, or in changes, nothing is left.

### Move one series along the other

Now make false data on purpose. Move inflation, swings and unemployment along by some months, so that they no longer fit the share. Do this for every possible shift, and count how often the link looks as strong as the real one.

```python
v, n = d[c].to_numpy(float), len(d)
real = abs(np.divide(*link(d)))
fake = [abs(np.divide(*link(pd.DataFrame(np.column_stack([v[:, 0], np.roll(v[:, 1:], k, axis=0)]), columns=c))))
        for k in range(12, n - 11)]
print(f"{np.mean(np.array(fake) >= real):.0%} of {len(fake)} shifts look as strong")      # 12% of 454
```

It does in 12% of the shifts. In a clear result this should be rare, below 5%. So two series this slow can look linked by chance more often than the usual standard error says.

## What you need

- **Python** with pandas and numpy.
- **The full script:** [replicate.py](https://github.com/CozyParker/replication-series/blob/main/guides/replicate-inflation-attention/replicate.py), which holds all the code on this page. It runs in a few seconds.

## Limits

- This does not show that the paper is wrong. The published number follows from the files, and [we grade it Exact]({{url:method}}). The authors do not claim that inflation is the cause.
- A trend is a strict test. Inflation itself fell slowly, so a trend can also take away a real effect. With a straight trend about half of the link remains, and it is not clear. If only inflation above 3% counts, the link stays clear with a straight trend, but not with a curve. So the test shows what the link rests on, not that there is none.
- In the euro area the link holds better. It is still clear there with both trends and in changes. [Our replication]({{url:attention-to-inflation}}) shows these tests, which we added later, and one that it does not pass.
- In the shifts, the months that fall off one end come back at the other. This joins 2021 to 1982, which is not natural.
- The data end in November 2021, before the highest inflation of recent years.

## Sources

- Bracha, A., Tang, J. (2025), "Inflation Levels and (In)Attention", Review of Economic Studies 92(3): 1564-1594. https://doi.org/10.1093/restud/rdae063. We did not read the journal's text, which is behind a paywall. We read the 2022 working paper and the authors' code and tables.
- Bracha, A., Tang, J. (2024), replication package, Zenodo. CC BY 4.0 (Creative Commons Attribution). https://doi.org/10.5281/zenodo.10652207. The survey is the Surveys of Consumers, University of Michigan.

Claude, an AI (artificial intelligence) model, wrote the code and drafted this guide. No person has checked the numbers.
