"""Rebuilds the main result of Garriga (2025) from the author's file, then puts it through two stress tests.
Usage: python replicate.py <Replication_ISQ_2025.dta>
Needs pandas, numpy, scipy."""
import sys
import numpy as np, pandas as pd
from scipy.stats import norm

# Step 1. Open the data
d = pd.read_stata(sys.argv[1], convert_categoricals=False).sort_values(["cowcode", "year"])
d["before"] = d.groupby("cowcode")["inf_ln"].shift().where(d.groupby("cowcode")["year"].diff() == 1)
d = d.dropna(subset=["inf_ln", "ldv", "before"])
print(len(d), d["cowcode"].nunique())                            # 7726 186

# Step 2. Fit the line
def fit(s, by_year=False):
    v = s[["inf_ln", "ldv", "before"]].astype(float)
    v = v - (v.groupby(s["year"]).transform("mean") if by_year else v.mean())
    y, X = v["inf_ln"].to_numpy(), v[["ldv", "before"]].to_numpy()
    B = np.linalg.inv(X.T @ X); b = B @ X.T @ y; e = y - X @ b
    k = 2 + (s["year"].nunique() if by_year else 1)
    se = np.sqrt((e @ e) / (len(y) - k) * B[0, 0])
    return f"{b[0]:.3f} {se:.3f} {2 * norm.sf(abs(b[0] / se)):.3f}"      # estimate, standard error, p-value

# Step 3. Match the number
print(fit(d))                                                    # -0.127 0.021 0.000

# Step 4. Look for odd values
print(d.nsmallest(3, "inf_ln")[["cname", "year", "inf_imp", "inf_ln"]].round(2).to_string(index=False))   # Iraq 1981: -25.30, -11.63
odd = (d["cname"] == "Iraq") & d["year"].isin([1981, 1982])
print(fit(d[~odd]))                                              # -0.097 0.017 0.000

# Step 5. Remove the world trend
print(fit(d, by_year=True))                                      # -0.063 0.023 0.005
