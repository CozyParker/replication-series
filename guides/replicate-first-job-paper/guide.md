## Steps

### Get the paper and the data

The paper is in the [Quarterly Journal of Economics](https://doi.org/10.1093/qje/qjag045). The study offered women near Kolkata a month of paid work, by lot. There were five kinds of jobs, from fully flexible work at home to an office job. Some women got no offer. Two to three months later, a second lot offered each woman one of the five kinds again. The number to match is in Table III: among women who had never worked for pay, a more flexible first offer raised the share who started the second job by 9 points.

Download the authors' package from [Harvard Dataverse](https://doi.org/10.7910/DVN/WWVKAE). It is one zip file of 285 MB (megabytes), free, with no account. You need six small files from its folder `data/source`, about 3 MB together.

```python
import numpy as np, pandas as pd

lots = pd.read_csv("weojm_randomized.csv")[["hid", "treatment", "strata_control"]]
offers = pd.read_csv("round2_treatment_offers.csv")
last = pd.read_csv("weojm_endline_survey.csv", usecols=["hid"])
before = pd.read_stata("weojm_ws1_survey.dta", convert_categoricals=False)[["hid", "ws1_a13_resp_empl_never"]]
track = pd.concat([pd.read_csv(f, dtype=str).set_axis(["hid", "answer", "refused", "began"], axis=1)
                   for f in ("round2_karya_tracking.csv", "round2_nondig_tracking.csv")]).dropna(subset="hid")
track["hid"] = track["hid"].astype(int)
print(len(lots), len(offers), len(track))             # 1670 1544 962
```

### Make one row for each woman

Bring both lots, the answer to the second offer, and earlier paid work into one table. Number the five kinds of jobs from most to least flexible. Then mark the women whose first job was more flexible than the second.

```python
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
```

### Match the number

Compare women with the same kind of second job, in the same area and group. Women without a first offer are the group to compare with.

```python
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
```

| Started the second job, points | Ours | Paper |
|---|---|---|
| Never worked for pay | 8.7 (3.8) | 9 (4) |
| All women | 4.5 (3.1) | 5 (3) |

Standard errors in brackets. The paper's numbers are in columns 1 and 3 of Table III, which have no extra control variables, like this short script. With them the paper has 9 and 4. [Our full replication]({{url:flexible-first-job}}) has 4.1 for all women and 8.6 for the first group.

### Split the outcome into its steps

Before a woman starts a job, she says yes to it. The files hold both. So run the same comparison for each step.

```python
print(effect("said_yes", never))                      # 0.8 (3.9)
print(effect("yes_not_started", never))               # -7.9 (2.6)
```

| Never worked for pay, points | Estimate | Standard error |
|---|---|---|
| Started | 8.7 | 3.8 |
| Said yes | 0.8 | 3.9 |
| Said yes, did not start | -7.9 | 2.6 |

We see no clear change in how many said yes. Fewer women said yes and then did not start.

Compare the other group too: women whose first job was as strict as the second, or stricter. In [our full replication]({{url:flexible-first-job}}) they also drop away less, though less clearly (-5.5 points, p = 0.066). So this step does not show that a flexible first job is special.

### Check who is missing

```python
d["record"] = d["answer"].notna() | d["began"].notna()
print((~d["record"]).sum())                           # 562 of 1524
print(d.groupby(second)["record"].mean().round(2).tolist())                  # 0.81, 0.75, 0.62, 0.58, 0.43
print(effect("record", never))                        # 0.8 (3.9): alike in the groups
```

562 of the 1,524 women have no record of an answer. Here they count as not saying yes, and the authors count them as not starting. Records are rarer for the stricter jobs, so most of these women probably turned the job down early. The share does not differ clearly between the groups. If it did, the split into steps could be misleading.

So where the change happens is our reading, not a proof. The interval for saying yes runs from -7 to +9 points, so a real change could hide in it. The published number follows from the files, and [we grade it Exact]({{url:method}}).

## What you need

- **Python** with pandas and numpy.
- **The full script:** [replicate.py](https://github.com/CozyParker/replication-series/blob/main/guides/replicate-first-job-paper/replicate.py), which holds all the code on this page. It runs in a few seconds.

## Limits

- This does not go against the paper. The paper looks at starting, not at saying yes. The authors name a change in attitudes as the main reason, and this split does not test that.
- For all women together the effect is not clear. Women who had worked before show no clear change (-2 points), but we cannot prove that the two groups differ (p = 0.11). With a strict correction for four results at once, the p-value rises from 0.02 to 0.08. [Our replication]({{url:flexible-first-job}}) shows how far the main number holds.
- We added the split into steps after we had seen that saying yes hardly changes. The check on saying yes was planned.
- The jobs lasted one month, in one city region, and all came from one organisation.

## Sources

- Ho, L., Jalota, S., Karandikar, A. (2026), "Bringing Work Home: Flexible Work Arrangements as Gateway Jobs for Women in West Bengal", Quarterly Journal of Economics 141(4): 3037-3094. https://doi.org/10.1093/qje/qjag045
- Ho, L., Jalota, S., Karandikar, A. (2026), replication files, Harvard Dataverse. Data and text: CC BY 4.0 (Creative Commons Attribution). Code: modified BSD (Berkeley Software Distribution) licence. https://doi.org/10.7910/DVN/WWVKAE

Claude, an AI (artificial intelligence) model, wrote the code and drafted this guide. No person has checked the numbers.
