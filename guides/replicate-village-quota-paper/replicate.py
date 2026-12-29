"""Rebuild one number of Heinze, Brulé and Chauchard (2025), then test it by redrawing the lot.
Put the two csv files from the authors' package (Harvard Dataverse, doi 10.7910/DVN/HOTD5N) in this folder.
Written by Claude (AI). Needs numpy and pandas."""
import numpy as np, pandas as pd

# 1. Read the two files
people = pd.read_csv("notable_survey.csv")
village = pd.read_csv("group-sarpanch-gramsevak_survey.csv").set_index("r_villageid")
print(len(people), len(village))                      # 1956 320

# 2. One number per village: the share who name the president as most influential
village["say"] = people.groupby("r_villageid")["sarpanch_most_influence_gp"].mean()
quota = village["reservation_women_admin"]

# 3. Match the number
a, b = village["say"][quota == 1], village["say"][quota == 0]
gap = a.mean() - b.mean()
se = np.sqrt(a.var() / len(a) + b.var() / len(b))
print(round(a.mean(), 3), round(b.mean(), 3), round(gap, 3), round(se, 3))   # 0.628 0.732 -0.105 0.031

# 4. Redraw the lot inside each block, 10,000 times
block = village.index // 100                          # our reading of the village number
inside = lambda v: v - v.groupby(block).transform("mean")
y = inside(village["say"]).to_numpy()
def slope(q):
    q = inside(pd.Series(q, village.index)).to_numpy()
    return (q @ y) / (q @ q)
real = slope(quota.to_numpy(float))
rng, cells = np.random.default_rng(1), [np.where(block == k)[0] for k in np.unique(block)]
def redraw():
    q = quota.to_numpy(float).copy()
    for i in cells: q[i] = rng.permutation(q[i])
    return slope(q)
fake = np.array([redraw() for _ in range(10000)])
print(round(real, 3), (abs(fake) >= abs(real)).sum(), "of", len(fake))

# 5. Who is being compared?
group = np.where(quota == 1, "women, reserved seat", np.where(village["sarpanch_female"] == 1, "women, no quota", "men, no quota"))
print(village.groupby(group)["say"].agg(["size", "mean"]).round(3))
