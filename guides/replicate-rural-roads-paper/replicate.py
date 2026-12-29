"""Rebuilds the main result of Asher and Novosad (2020) from the authors' file, then counts farm workers a second way.
Usage: python replicate.py <pmgsy_working_aer_mainsample.dta> <shrid1_shrid2_key.csv> <pc11_pca_clean_shrid.csv>
Needs pandas, numpy, scipy."""
import sys
import numpy as np, pandas as pd
from scipy.stats import norm

# Step 1. Open the data
d = pd.read_stata(sys.argv[1], convert_categoricals=False).copy()
print(len(d))                                                    # 11432

# Step 2. Compare villages across the line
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

# Step 3. Match the number
farm = "nco2d_cultiv_share"                                      # share of workers in farm work
print(fit(d, farm, "r2012", "t"))                                # -0.092 0.043 0.033

# Step 4. Stress it
d["district"] = d["pc01_state_id"].astype(str) + "-" + d["pc01_district_id"].astype(str)
print(fit(d, farm, "r2012", "t", "district"))                    # -0.092 0.051 0.072
print(fit(d[d["pc01_state_id"].astype(int) != 21], farm, "r2012", "t"))      # no Odisha: -0.047 0.042 0.262

# Step 5. Count the workers a second way
key = pd.read_csv(sys.argv[2]).drop_duplicates("shrid1").set_index("shrid1")["shrid2"]
c = pd.read_csv(sys.argv[3], low_memory=False).set_index("shrid2").filter(regex="^pc11_pca_(tot_work|main_cl|marg_cl|main_al|marg_al)_p$")
c.columns = c.columns.str[9:-2]
share = c[["main_cl", "marg_cl", "main_al", "marg_al"]].sum(axis=1) / c["tot_work"].where(c["tot_work"] > 0)
d["census"] = d["shrid"].astype(str).map(key).map(share)
print(fit(d, "census", "r2012", "t"), d["census"].notna().sum())  # -0.012 0.031 0.701 11431
