## Steps

### Get the paper and the data

The paper is forthcoming in Econometrica. An earlier version is free at the [National Bureau of Economic Research](https://www.nber.org/papers/w26224). In Rajasthan, India, a lot split 183 police stations. Some got checkpoints against drunk driving that rotated between three places. Some got checkpoints that always stood at the same place. The others got none.

The number to match is in Table 4, column 3: with rotating checkpoints there are 0.0116 fewer night accidents a day for each station. It is for stations whose own staff ran the checkpoints. A second lot gave some stations a team from the police lines, and the regression has a separate term for them.

Download the authors' package from [Zenodo](https://zenodo.org/records/20935306). It is one zip file of 19.8 MB (megabytes), free, with no account. You need one file from its folder `2_data`. It has one row for each station and month. A month in which checkpoints began or ended has more than one row. The stations have no names in it.

```python
import numpy as np, pandas as pd

d = pd.read_stata("MonthlyDataset_pilot_anon.dta", convert_categoricals=False)
d["station"] = d.groupby(["distcode", "thanacode"]).ngroup()
night = d[d.deaths_dark.notna()].copy()       # January and February 2012 have no night count
print(len(d), len(night), night.station.nunique())
```

It prints 5,090 rows, 4,724 rows with a night count, and 183 stations.

### Match the number

This is a regression of night accidents on the share of days with checkpoints (the period itself and the 90 days after it), with one dummy for each station and each month. Longer rows count more.

```python
x = ["surpriseXpooled", "fixedXpooled", "linesXpooled"]
dummies = pd.get_dummies(night[["station", "month"]].astype(str), drop_first=True)
X = np.column_stack([night[x], np.ones(len(night)), dummies]).astype(float)
y, w = night.accidents_dark.to_numpy(float), night.mweight.to_numpy(float)
b = np.linalg.lstsq(X * np.sqrt(w)[:, None], y * np.sqrt(w), rcond=None)[0]
print("rotating", round(b[0], 4), "fixed", round(b[1], 4))
```

Ours is -0.0116 for rotating checkpoints and -0.0027 for fixed ones. The paper has the same numbers.

### Make one number for each station

To see how luck works, make it simple. For each station, take night accidents a day from September to December 2011, when the main round ran and just after. Subtract the same for February to August 2011.

```python
def rate(rows):                               # night accidents for each station and day
    s = (rows.accidents_dark * rows.mweight).groupby(rows.station).sum()
    return s / rows.mweight.groupby(rows.station).sum()

before = night[(night.month >= "2011-02-01") & (night.month <= "2011-08-01")]
after = night[(night.month >= "2011-09-01") & (night.month <= "2011-12-01")]
s = pd.DataFrame({"before": rate(before), "after": rate(after)})
s = s.join(after.groupby("station")[["tc_strategy", "distcode", "highway"]].first()).dropna()   # one station has no numbers before
s["change"] = s.after - s.before
group = s.tc_strategy.to_numpy()              # 0 no checkpoints, 1 fixed, 2 rotating
for g, name in enumerate(["none", "fixed", "rotating"]):
    print(name, (group == g).sum(), s.loc[group == g, ["before", "after", "change"]].mean().round(4).tolist())
```

| Group | Stations | Before | After | Change |
|---|---|---|---|---|
| No checkpoints | 60 | 0.0346 | 0.0361 | +0.0015 |
| Fixed | 62 | 0.0336 | 0.0378 | +0.0043 |
| Rotating | 60 | 0.0394 | 0.0311 | -0.0082 |

One station has no numbers before, so 182 are used. Rotating against none is -0.0082 less 0.0015, or -0.0097. Fixed against none is +0.0028. This is not the paper's own number. It uses fewer months, no regression, and both kinds of teams together.

### Draw the lots again

Give each station a new group, by chance. Do this only among stations of the same district that are alike in having a national highway or not, because the real lot was drawn in such groups. The new groups had no effect on the accidents. So any difference between them is luck.

```python
value = s.change.to_numpy()
block = s.groupby(["distcode", "highway"]).ngroup().to_numpy()
gap = lambda g, k: value[g == k].mean() - value[g == 0].mean()
real = [gap(group, 1), gap(group, 2)]
rng = np.random.default_rng(1)
draws = []
for i in range(5000):
    new = group.copy()
    for k in np.unique(block):                # mix the groups only among similar stations
        here = np.flatnonzero(block == k)
        new[here] = rng.permutation(group[here])
    draws.append([gap(new, 1), gap(new, 2)])
draws = np.array(draws)
```

### Count

How often is the difference at least as large as the real one, up or down?

```python
for j, name in enumerate(["fixed", "rotating"]):
    share = (abs(draws[:, j]) >= abs(real[j])).mean()
    print(name, "real", round(real[j], 4), "as large by chance", round(100 * share, 1), "%", "95% of draws within", np.quantile(draws[:, j], [.025, .975]).round(4))
```

| Against no checkpoints | Real difference | New draws as large | 95% of new draws lie within |
|---|---|---|---|
| Rotating | -0.0097 | 2.1% | -0.0089 to 0.0075 |
| Fixed | +0.0028 | 51% | -0.0084 to 0.0079 |

For rotating checkpoints, luck gives this only about 2 times in 100. For fixed ones it does so half of the time, so we cannot tell them from luck. That does not show that they do nothing.

The share for rotating checkpoints is a p-value. It needs no assumption about the shape of the data, only that you know how the lot was drawn. Here we know it in part (see Limits).

## What you need

- **Python** with pandas and numpy.
- **The full script:** [replicate.py](https://github.com/CozyParker/replication-series/blob/main/guides/replicate-drawing-lots/replicate.py), which holds all the code on this page. It runs in a few seconds.

## Limits

- This tests luck, and nothing else. It does not say if the accidents were recorded well, or if the effect lasts.
- The real lot also used the number of past accidents to make its groups. Those exact groups are not in the package. We use district and highway only.
- "Night" is a mark in the police files. If we count by the hour written there, the paper's effect looks smaller, about a fifth fewer accidents and not a third, but it is still clear. We added that look later. [Our replication]({{url:police-checkpoints}}) shows it, with 2,000 new draws for the paper's own regression: 3 of them give an effect as large.
- The published numbers follow from the files, and [we grade them Exact]({{url:method}}).

## Sources

- Banerjee, A., Duflo, E., Jean, L.-M., Keniston, D., Singh, N. (2026), "The Efficient Deployment of Police Resources: Theory and New Evidence from a Randomized Drunk Driving Crackdown in India", forthcoming in Econometrica. Working paper: https://www.nber.org/papers/w26224.
- The same authors (2026), replication package, Zenodo. Its licence file says CC BY 4.0 (Creative Commons Attribution), its README file says no commercial use for the data. https://zenodo.org/records/20935306.

Claude, an AI (artificial intelligence) model, wrote the code and drafted this guide. No person has checked the numbers.
