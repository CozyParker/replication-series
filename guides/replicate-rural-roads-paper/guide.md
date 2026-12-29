## Steps

### Get the paper and the data

The paper is in the [American Economic Review](https://doi.org/10.1257/aer.20180268). Find the number to match first: Table 5, column 1, -0.092, with a standard error of 0.043 and 11,432 villages. It says that after a new road, about 9 in every 100 workers leave farm work.

Then download three files:

- **The authors' data:** `pmgsy_working_aer_mainsample.dta`, from [openICPSR project 109703](https://doi.org/10.3886/E109703V2). You need a free account.
- **The 2011 Census:** `pc11_pca_clean_shrid.csv`, from [SHRUG](https://www.devdatalab.org/shrug_download/) (Socioeconomic High-resolution Rural-Urban Geographic Platform for India), version 2.2.
- **The village codes:** `shrid1_shrid2_key.csv`, also from SHRUG. It links the authors' older village codes to the newer ones.

Write down what could be wrong before you see any result. Three of ours were villages in one district moving together, one state driving the result, and the way farm workers are counted.

```python
import numpy as np, pandas as pd
from scipy.stats import norm

d = pd.read_stata("pmgsy_working_aer_mainsample.dta", convert_categoricals=False).copy()
print(len(d))                                                    # 11432
```

### Find the fair comparison

India's rural road programme gave priority to villages above 500 or 1,000 people. A village just above the line and one just below are much alike, but their chances of a road differ. This is a fuzzy RD (Regression Discontinuity).

The function below fits it. Villages near the line count more, and each village is compared only with others in its own district and at the same line.

```python
line = ["left", "right"]                                         # people below and above the line
village = ["primary_school", "med_center", "elect", "tdist", "irr_share", "ln_land", "pc01_lit_share", "pc01_sc_share",
           "bpl_landed_share", "bpl_inc_source_sub_share", "bpl_inc_250plus"]
def fit(d, y, x, push, group=None):
    s = d.dropna(subset=[y, x, push, *line, *village])
    w = s["kernel_tri_ik"].to_numpy(float)                       # villages near the line count more
    def inside(cols):                                            # compare only inside a district and its line
        total = lambda m: m.groupby(s["vhg_dist_id"]).transform("sum")
        m = s[cols].astype(float)
        mean = total(m.mul(w, axis=0)).div(total(pd.Series(w, s.index)), axis=0)
        return (m - mean).to_numpy() * np.sqrt(w)[:, None]
    Y, X, Z = inside([y])[:, 0], inside([x, *line, *village]), inside([push, *line, *village])
    X1 = Z @ np.linalg.lstsq(Z, X, rcond=None)[0]                # part of the road that the line explains
    A = np.linalg.pinv(X1.T @ X1); b = A @ X1.T @ Y
    e = pd.DataFrame(X1 * (Y - X @ b)[:, None])
    if group: e = e.groupby(s[group].to_numpy()).sum()
    adjust = len(e) / (len(e) - 1) if group else 1
    se = np.sqrt((A @ (e.T.to_numpy() @ e.to_numpy()) @ A * adjust)[0, 0])
    return f"{b[0]:.3f} {se:.3f} {2 * norm.sf(abs(b[0] / se)):.3f}"      # effect, standard error, p-value
print(fit(d, "r2012", "t", "t"))                                 # 0.215 0.016 0.000
```

The line raises the chance of a new road by 21 percentage points. Without a clear jump here, stop: there is nothing to learn from the line.

### Match the number

Being above the line does not guarantee a road. So the function first uses the line to predict who got a road. Then it asks how farm work changes with that prediction.

```python
farm = "nco2d_cultiv_share"                                      # share of workers in farm work
print(fit(d, farm, "r2012", "t"))                                # -0.092 0.043 0.033
```

| Effect of a new road on farm work | Ours | Paper |
|---|---|---|
| Estimate | -0.092 | -0.092 |
| Standard error | 0.043 | 0.043 |
| Villages | 11,432 | 11,432 |

### Stress it

First let villages in the same district move together. Then leave out one state, Odisha.

```python
d["district"] = d["pc01_state_id"].astype(str) + "-" + d["pc01_district_id"].astype(str)
print(fit(d, farm, "r2012", "t", "district"))                    # -0.092 0.051 0.072
print(fit(d[d["pc01_state_id"].astype(int) != 21], farm, "r2012", "t"))      # no Odisha: -0.047 0.042 0.262
```

The first check keeps the estimate but widens its range, and the p-value goes from 0.033 to 0.072. Without Odisha the fall is about half as large, 4.7 points, and not significant at the 5% level. [Our replication]({{url:rural-roads-farm-work}}) lists the other checks.

### Count the workers again

The authors' count of farm workers comes from the SECC (Socioeconomic and Caste Census) of 2012. The Population Census of 2011 also counts them. Join it to the same villages and change nothing else.

```python
key = pd.read_csv("shrid1_shrid2_key.csv").drop_duplicates("shrid1").set_index("shrid1")["shrid2"]
c = pd.read_csv("pc11_pca_clean_shrid.csv", low_memory=False).set_index("shrid2").filter(regex="^pc11_pca_(tot_work|main_cl|marg_cl|main_al|marg_al)_p$")
c.columns = c.columns.str[9:-2]
share = c[["main_cl", "marg_cl", "main_al", "marg_al"]].sum(axis=1) / c["tot_work"].where(c["tot_work"] > 0)
d["census"] = d["shrid"].astype(str).map(key).map(share)
print(fit(d, "census", "r2012", "t"), d["census"].notna().sum())  # -0.012 0.031 0.701 11431
```

Now the fall is 1.2 points, and the 95% range goes from a fall of 7.2 to a rise of 4.9. One village of the 11,432 has no match in the Census file.

### Say what it means

Write three things beside your number:

- **How close it is.** Ours is the same to three decimals. [We grade that Exact]({{url:method}}).
- **What a match does not show.** It shows that the number follows from the authors' data. It does not test how that data was built.
- **What the second count adds.** It does not confirm the fall. It does not rule it out either: the gap between the two counts could still be chance (p = 0.09).

## What you need

- **Python** with pandas, numpy and scipy.
- **Space:** about 335 MB (megabytes) for the three files.
- **The full script:** [replicate.py](https://github.com/CozyParker/replication-series/blob/main/guides/replicate-rural-roads-paper/replicate.py), which holds all the code on this page.

## Why the two counts may differ

Just below the line, the Census finds 41 hired farm workers in every 100 workers. The authors' file has 5. Many of them may be in that file only as "labourer". This is our inference. We have not asked the authors. [Our replication]({{url:rural-roads-farm-work}}) sets out the evidence.

## Limits

- The guide rebuilds one column of one table.
- It starts from the authors' finished file. It does not rebuild that file from the raw sources.
- The Census was taken about a year before the SECC, so some roads were newer or not yet finished.

## Sources

- Asher, S. and P. Novosad (2020), "Rural Roads and Local Economic Development", American Economic Review 110(3): 797-823. https://doi.org/10.1257/aer.20180268.
- Asher, S. and P. Novosad (2020), replication data, openICPSR 109703, version 2. https://doi.org/10.3886/E109703V2. Not republished here.
- SHRUG 2.2, Development Data Lab: Population Census 2011 and village codes. Licence: CC BY-NC-SA 4.0 (Creative Commons Attribution-NonCommercial-ShareAlike). https://www.devdatalab.org/shrug

Claude, an AI (artificial intelligence) model, wrote the code and drafted this guide. Varun Singoor approved it.
