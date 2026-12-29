"""Rebuilds the main result of Dincecco, Fenske, Menon and Mukherjee (2022) from the authors' file, then tests it with fake maps.
Usage: python replicate.py <conflictexposure.dta>
Needs pandas, numpy."""
import sys
import numpy as np, pandas as pd

# Step 1. Open the data
geo = "latitude_gadm longitude_gadm altit nprug precip ramank dryrice wrice wheat kmal".split()
d = pd.read_stata(sys.argv[1], convert_categoricals=False)
d = d[~d["district_gadm"].isin(["Nicobar Islands", "South Andaman", "North and Middle Andaman", "Lakshadweep"])]
d = d.dropna(subset=["lnlights_001", "Land_250_1757", "lnpdgpd1990"] + geo)
print(len(d), d["state_gadm"].nunique())                         # 660 34

# Step 2. Compare districts of the same state
def fit(s, x):
    c = s[["lnpdgpd1990"] + geo]
    C = np.column_stack([(c - c.mean()) / c.std(), pd.get_dummies(s["state_gadm"]).astype(float)])
    out = lambda v: v - C @ np.linalg.lstsq(C, v, rcond=None)[0]        # take out population, geography and state
    x, y = out(x), out(s["lnlights_001"].to_numpy(float))
    b = x @ y / (x @ x); e = y - b * x
    k = 1 + np.linalg.matrix_rank(C)
    se = np.sqrt((x**2 @ e**2) / (x @ x)**2 * len(y) / (len(y) - k))
    return b, se, b / se

# Step 3. Match the number
real = fit(d, d["Land_250_1757"].to_numpy(float))
print("%.3f %.3f %.1f" % real)                                   # 1.465 0.370 4.0

# Step 4. Draw fake maps
la, lo = np.radians(d["latitude_gadm"].to_numpy()), np.radians(d["longitude_gadm"].to_numpy())
a = np.sin((la[:, None] - la) / 2)**2 + np.cos(la[:, None]) * np.cos(la) * np.sin((lo[:, None] - lo) / 2)**2
km = 12742 * np.arcsin(np.sqrt(a))                               # distance between every two districts
smooth = np.linalg.cholesky(np.exp(-km / 300) + 1e-8 * np.eye(len(d)))
rng = np.random.default_rng(1)
fake = np.array([abs(fit(d, smooth @ rng.standard_normal(len(d)))[2]) for _ in range(1000)])
print("%.0f%% %.1f%%" % (100 * (fake > 1.96).mean(), 100 * (fake >= real[2]).mean()))   # 20% 0.9%

# Step 5. Leave out one state at a time
one = {s: fit(d[d["state_gadm"] != s], d.loc[d["state_gadm"] != s, "Land_250_1757"].to_numpy(float))[0] for s in d["state_gadm"].unique()}
print(pd.Series(one).sort_values().round(3).head(3).to_string())  # Uttar Pradesh 0.819, Jammu and Kashmir 1.079, Maharashtra 1.165
