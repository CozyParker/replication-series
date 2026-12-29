"""Rebuild one number of Ho, Jalota and Karandikar (2026), then look at the step between saying yes and starting.
Put six files from the folder "data/source" of the authors' package (Harvard Dataverse, doi 10.7910/DVN/WWVKAE) in this folder.
Written by Claude (AI). Needs numpy and pandas."""
import numpy as np, pandas as pd

# 1. Read the files
lots = pd.read_csv("weojm_randomized.csv")[["hid", "treatment", "strata_control"]]
offers = pd.read_csv("round2_treatment_offers.csv")
last = pd.read_csv("weojm_endline_survey.csv", usecols=["hid"])
before = pd.read_stata("weojm_ws1_survey.dta", convert_categoricals=False)[["hid", "ws1_a13_resp_empl_never"]]
track = pd.concat([pd.read_csv(f, dtype=str).set_axis(["hid", "answer", "refused", "began"], axis=1)
                   for f in ("round2_karya_tracking.csv", "round2_nondig_tracking.csv")]).dropna(subset="hid")
track["hid"] = track["hid"].astype(int)
print(len(lots), len(offers), len(track))             # 1670 1544 962

# 2. One row per woman in the second lot
d = lots.merge(last, on="hid").merge(offers, on="hid").merge(before, on="hid").merge(track, on="hid", how="left")
print(len(d))                                         # 1524
form = {"Flex": 1, "Time": 2, "Child": 3, "Timechild": 4, "Loc": 5}          # 1 most flexible, 5 the office
second = d["round2_treatment"].str.split("_").str[1].map(form)
first = d["treatment"].str.split("_").str[0].map(form).mask(d["treatment"].str.endswith("Upgrade"), 1)
d["flexible_first"] = (first < second).astype(float)  # an upgraded woman had the most flexible job; no offer: 0
d["other_first"] = (first >= second).astype(float)
no, began = d["answer"].str.lower().eq("no"), d["began"].str.upper().eq("TRUE")
d["started"] = (began & ~no).astype(float)
d["said_yes"] = ((d["answer"].str.lower().eq("yes") | began) & ~no).astype(float)
d["yes_not_started"] = d["said_yes"] - d["started"]

# 3. Match the number: women who had never worked for pay
def effect(outcome, who):
    x = d[who]
    same = pd.get_dummies(pd.DataFrame({"job": second[who], "area": x["strata_control"]}).astype(str), dtype=float).to_numpy()
    X = np.column_stack([x["flexible_first"], x["other_first"], same]); y = x[outcome].to_numpy()
    inv = np.linalg.pinv(X.T @ X); b = inv @ X.T @ y; e = y - X @ b; n, k = len(y), np.linalg.matrix_rank(X)
    se = np.sqrt(np.diag(inv @ (X.T * e**2) @ X @ inv) * n / (n - k))
    return f"{outcome}: {100 * b[0]:.1f} points ({100 * se[0]:.1f}), {n} women"
never = d["ws1_a13_resp_empl_never"].eq(1)
print(effect("started", never))                       # 8.7 (3.8), 1049 women
print(effect("started", never | True))                # 4.5 (3.1), 1524 women

# 4. Split the outcome
print(effect("said_yes", never))                      # 0.8 (3.9)
print(effect("yes_not_started", never))               # -7.9 (2.6)

# 5. Who is missing?
d["record"] = d["answer"].notna() | d["began"].notna()
print((~d["record"]).sum())                           # 562 of 1524
print(d.groupby(second)["record"].mean().round(2).tolist())                  # 0.81, 0.75, 0.62, 0.58, 0.43
print(effect("record", never))                        # 0.8 (3.9): alike in the groups
