"""Rebuilds the main result of Becker (2025) from the author's file, then shows which countries carry it.
Usage: python replicate.py <WVS.dta>
Needs pandas, numpy, scipy."""
import sys
import numpy as np, pandas as pd
from scipy.stats import t as student

# Step 1. Open the data
with pd.io.stata.StataReader(sys.argv[1]) as r:
    d = r.read(convert_categoricals=False); label = r.variable_labels()
view, herd, tongue = "std_abortion_disapproval", "std_herding", "ethnologue_name"
d = d.dropna(subset=[view, "age", "female"])
print(len(d), d[tongue].nunique())                               # 205201 138

# Step 2. Compare people inside one country
flags = [c for c in d if c.startswith("country_fe_")]
d["country"] = d[flags].idxmax(axis=1).map(lambda c: label[c].split("==")[1])
d = d[["country", tongue, view, herd]].astype({view: float, herd: float})
def fit(s):
    x, y = [s[c] - s.groupby("country")[c].transform("mean") for c in (herd, view)]
    b = (x * y).sum() / (x * x).sum()                            # the slope inside countries
    e = (x * (y - b * x)).groupby(s[tongue]).sum()               # one sum for each language
    n, k, g = len(s), s["country"].nunique() + 1, s[tongue].nunique()
    se = np.sqrt((e ** 2).sum() * g / (g - 1) * (n - 1) / (n - k)) / (x * x).sum()
    return f"{b:.3f} {se:.3f} {2 * student.sf(abs(b / se), g - 1):.3f}"     # estimate, standard error, p-value

# Step 3. Match the number
print(fit(d))                                                    # 0.049 0.011 0.000

# Step 4. Find the countries that carry it
x = d[herd] - d.groupby("country")[herd].transform("mean")
share = (x ** 2).groupby(d["country"]).sum() / (x ** 2).sum()
print(share.nlargest(3).round(2).to_dict())                      # {'South Africa': 0.58, 'Kazakhstan': 0.19, 'Ethiopia': 0.05}

# Step 5. Leave them out
print(fit(d[d["country"] != "South Africa"]))                    # 0.028 0.015 0.055
print(fit(d[~d["country"].isin(["South Africa", "Kazakhstan"])]))           # 0.018 0.022 0.431
