# Rebuild one number of Banerjee and others (2026), then test it by drawing the lot again.
# Data: https://zenodo.org/records/20935306 (free; its README file allows no commercial use). Put MonthlyDataset_pilot_anon.dta beside this file.

# 1. Get the data
import numpy as np, pandas as pd

d = pd.read_stata("MonthlyDataset_pilot_anon.dta", convert_categoricals=False)
d["station"] = d.groupby(["distcode", "thanacode"]).ngroup()
night = d[d.deaths_dark.notna()].copy()       # January and February 2012 have no night count
print(len(d), len(night), night.station.nunique())

# 2. Match the number
x = ["surpriseXpooled", "fixedXpooled", "linesXpooled"]
dummies = pd.get_dummies(night[["station", "month"]].astype(str), drop_first=True)
X = np.column_stack([night[x], np.ones(len(night)), dummies]).astype(float)
y, w = night.accidents_dark.to_numpy(float), night.mweight.to_numpy(float)
b = np.linalg.lstsq(X * np.sqrt(w)[:, None], y * np.sqrt(w), rcond=None)[0]
print("rotating", round(b[0], 4), "fixed", round(b[1], 4))

# 3. One number for each station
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

# 4. Draw the lot again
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

# 5. Count
for j, name in enumerate(["fixed", "rotating"]):
    share = (abs(draws[:, j]) >= abs(real[j])).mean()
    print(name, "real", round(real[j], 4), "as large by chance", round(100 * share, 1), "%", "95% of draws within", np.quantile(draws[:, j], [.025, .975]).round(4))
