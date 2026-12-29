"""Rebuild one number of Somville and Vandewalle (2023), then check what the weekly wage is made of.
Put three files from the folder "input" of the authors' package (Harvard Dataverse, doi 10.7910/DVN/OQA5AL) in this folder.
Written by Claude (AI). Needs numpy and pandas."""
import numpy as np, pandas as pd

# 1. Read the three files
read = lambda f: pd.read_stata(f, convert_categoricals=False)
weekly, homes, bank = read("survey_data_weekly.dta"), read("survey_data.dta"), read("administrative_data_full.dta")
print(len(weekly), len(homes))                        # 2685 204

# 2. One row per household and week
key = ["hhn_long", "interview_date"]
d = weekly.merge(bank[key + ["week"]], on=key).merge(homes[["hhn_long", "account_new"]], on="hhn_long")
d = d.rename(columns={"hhn_long": "home", "account_new": "offered"})

# 3. Match the number
effects = pd.get_dummies(d[["home", "week"]].astype(int).astype(str), dtype=float).to_numpy()
def tie(wage, rows=slice(None)):
    food, w, t, e = (np.asarray(v, float)[rows] for v in (np.arcsinh(d["exp_food"]), np.arcsinh(wage), d["offered"], effects))
    X = np.column_stack([w, w * t]); clean = lambda v: v - e @ np.linalg.lstsq(e, v, rcond=None)[0]
    y, X = clean(food), clean(X); inv = np.linalg.inv(X.T @ X); b = inv @ X.T @ y
    s = pd.DataFrame(X * (y - X @ b)[:, None]).groupby(d["home"].to_numpy()[rows]).sum().to_numpy()
    se = np.sqrt(np.diag(inv @ s.T @ s @ inv))        # errors by household; without a small-sample factor
    return pd.DataFrame({"tie": b, "se": se}, index=["not offered", "difference"]).round(3)
print(tie(d["wage"]))                                 # 0.039, -0.052

# 4. What is the wage made of?
seen = set(zip(d["home"], d["week"]))
d["after"] = [(h, w - 1) in seen for h, w in zip(d["home"], d["week"])]      # was there an interview the week before?
print(d.groupby("after")["wage"].agg(weeks="size", lowest="min", none=lambda w: (w == 0).sum(), exactly_150=lambda w: (w == 150).sum()))

# 5. Take the payment out and run it again
print(tie(d["wage"] - 150 * d["after"]))              # 0.024, -0.011
print(tie(d["wage"], ~d["after"].to_numpy()))         # only weeks without a payment: 0.064, -0.067
