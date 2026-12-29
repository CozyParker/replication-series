## Steps

### Get the paper and the data

The paper is in [The Economic Journal](https://doi.org/10.1093/ej/ueab089), and the accepted version is [free at Warwick](https://wrap.warwick.ac.uk/159007/). Find the number to match first: Table 1, column 3. It is 1.465, with a standard error of 0.370 and 660 districts. Districts nearer to more battles fought between 1000 and 1757 have more light at night today.

Then download the authors' package from [Zenodo](https://doi.org/10.5281/zenodo.5583263). It is one zip file of 33 MB (megabytes), free, with no account. You need `conflictexposure.dta`, in the folder `3 replication package/Data`.

```python
import numpy as np, pandas as pd

geo = "latitude_gadm longitude_gadm altit nprug precip ramank dryrice wrice wheat kmal".split()
d = pd.read_stata("conflictexposure.dta", convert_categoricals=False)
d = d[~d["district_gadm"].isin(["Nicobar Islands", "South Andaman", "North and Middle Andaman", "Lakshadweep"])]
d = d.dropna(subset=["lnlights_001", "Land_250_1757", "lnpdgpd1990"] + geo)
print(len(d), d["state_gadm"].nunique())                         # 660 34
```

`Land_250_1757` is exposure to battles, `lnlights_001` is the logarithm of light at night plus 0.01, and `lnpdgpd1990` is the logarithm of population density. The authors leave out four island districts.

### Compare districts of the same state

Rich states differ from poor ones in many ways. So take the state, population density and geography out of both columns, and compare what is left.

```python
def fit(s, x):
    c = s[["lnpdgpd1990"] + geo]
    C = np.column_stack([(c - c.mean()) / c.std(), pd.get_dummies(s["state_gadm"]).astype(float)])
    out = lambda v: v - C @ np.linalg.lstsq(C, v, rcond=None)[0]        # take out population, geography and state
    x, y = out(x), out(s["lnlights_001"].to_numpy(float))
    b = x @ y / (x @ x); e = y - b * x
    k = 1 + np.linalg.matrix_rank(C)
    se = np.sqrt((x**2 @ e**2) / (x @ x)**2 * len(y) / (len(y) - k))
    return b, se, b / se
```

### Match the number

```python
real = fit(d, d["Land_250_1757"].to_numpy(float))
print("%.3f %.3f %.1f" % real)                                   # 1.465 0.370 4.0
```

| Link between old battles and light | Ours | Paper |
|---|---|---|
| Estimate | 1.465 | 1.465 |
| Standard error | 0.370 | 0.370 |
| Districts | 660 | 660 |

The third number printed is the t value, the estimate divided by its standard error. By the usual rule, 1.96 or more passes.

### Draw fake maps

Near districts share battles, and they share light. The usual rule treats them as separate, so it is too easy to pass. To see how easy, draw random maps in which near districts get similar values, and run the same test on each.

```python
la, lo = np.radians(d["latitude_gadm"].to_numpy()), np.radians(d["longitude_gadm"].to_numpy())
a = np.sin((la[:, None] - la) / 2)**2 + np.cos(la[:, None]) * np.cos(la) * np.sin((lo[:, None] - lo) / 2)**2
km = 12742 * np.arcsin(np.sqrt(a))                               # distance between every two districts
smooth = np.linalg.cholesky(np.exp(-km / 300) + 1e-8 * np.eye(len(d)))
rng = np.random.default_rng(1)
fake = np.array([abs(fit(d, smooth @ rng.standard_normal(len(d)))[2]) for _ in range(1000)])
print("%.0f%% %.1f%%" % (100 * (fake > 1.96).mean(), 100 * (fake >= real[2]).mean()))   # 20% 0.9%
```

About 20% of the random maps pass, where only 5% should. But only 0.9% are as strong as the real map. The 300 sets how fast likeness fades with distance, in kilometres. It comes from the battle column itself. Try other values too.

### Leave out one state at a time

```python
one = {s: fit(d[d["state_gadm"] != s], d.loc[d["state_gadm"] != s, "Land_250_1757"].to_numpy(float))[0] for s in d["state_gadm"].unique()}
print(pd.Series(one).sort_values().round(3).head(3).to_string())  # Uttar Pradesh 0.819, Jammu and Kashmir 1.079, Maharashtra 1.165
```

Without Uttar Pradesh the estimate falls by 44%. No other state changes it as much. The authors ran this check too (their Figure A.4). The number follows from the file, and [we grade it Exact]({{url:method}}). A match is still the start of a check, not the end.

## What you need

- **Python** with pandas and numpy.
- **The full script:** [replicate.py](https://github.com/CozyParker/replication-series/blob/main/guides/replicate-battles-paper/replicate.py), which holds all the code on this page. It runs in less than a minute.

## Limits

- The curve behind the fake maps is a rough fit, and real battles are less evenly spread than these maps. [Our replication]({{url:old-battles-district-development}}) used 2,000 maps, of which 22% passed and 0.9% were as strong as the real one. With other values for the distance, between 0.2% and 1.1% were as strong. With battles placed at random in place of smooth maps, it was 1.7% to 3.4%.
- Counting whole states instead of districts is stricter still. The link then misses the 5% level in the strictest version (p = 0.137). The authors report this too. They also ran two tests of their own for likeness between neighbours, and the link passed both.
- None of this proves that war made places richer. Battles may have been fought near places that were already settled.
- The guide rebuilds one column of one table. It does not check the list of battles.

## Sources

- Dincecco, M., Fenske, J., Menon, A., Mukherjee, S. (2022), "Pre-Colonial Warfare and Long-Run Development in India", The Economic Journal 132(643): 981-1010. https://doi.org/10.1093/ej/ueab089
- Forshaw, R., Ölkers, T., Sethi, R., Sovani, M. (2025), "A comment on Dincecco et al. (2022): Pre-colonial warfare and long-run development in India", Canadian Journal of Economics 58(1): 75-96. An earlier replication of the same paper. https://doi.org/10.1111/caje.12693
- Dincecco, M., Fenske, J., Menon, A., Mukherjee, S. (2021), Replication Package for: Pre-Colonial Warfare and Long-Run Development in India, Zenodo. Licence: CC BY 4.0 (Creative Commons Attribution). https://doi.org/10.5281/zenodo.5583263

Claude, an AI (artificial intelligence) model, wrote the code and drafted this guide. No person has checked the numbers.
