## Steps

### Get the paper and the data

The paper is open at the [Journal of Behavioral and Experimental Economics](https://doi.org/10.1016/j.socec.2026.102556) (2026). In Chhattisgarh, 472 people got 50 rupees each and could send a part to a stranger. The sum was tripled, and the stranger decided how much to send back. In the first round there was no name. In the second round each person drew a first name and heard if it was a woman or a man. There were 44 names, 22 women and 22 men.

The number to match is -1.90: how many rupees less a woman got than a man in the second round.

Download `lab_data_senders-final.dta` from [Zenodo](https://zenodo.org/records/17109143). It has 0.6 MB (megabytes) and is free, with no account. It holds answers of single people. Keep it on your computer, and publish only results for groups.

```python
import numpy as np, pandas as pd
d = pd.read_stata("lab_data_senders-final.dta", convert_categoricals=False)
d = d.rename(columns={"r1_g1_sent": "before", "r2_g1_sent": "after",
                      "r2_gender2": "woman", "r2_player2_ID": "name"}).copy()
print(len(d), "senders;", d.name.nunique(), "receivers")
```

It prints 472 senders and 44 receivers.

### Compare the groups after the name

The function `effect` compares the two groups. It holds the village and the interviewer equal, as the paper does, and gives the difference with its standard error.

```python
print(d.groupby("woman").after.agg(["size", "mean"]).round(2))

places = pd.get_dummies(d[["village_ID", "enumerator_ID"]].astype(str), drop_first=True)
def effect(outcome, *equal):
    X = np.column_stack([d.woman, np.ones(len(d)), places, *[d[c] for c in equal]]).astype(float)
    y = d[outcome].to_numpy(float)
    b, _, rank, _ = np.linalg.lstsq(X, y, rcond=None)
    e, A = y - X @ b, np.linalg.pinv(X.T @ X)
    V = A @ (X.T * e**2) @ X @ A * len(d) / (len(d) - rank)
    return b[0], V[0, 0] ** 0.5
def show(label, r):
    print(f"{label}: {r[0]:.2f} (standard error {r[1]:.2f}), "
          f"from {r[0] - 1.965 * r[1]:.1f} to {r[0] + 1.965 * r[1]:.1f}")
show("After the name", effect("after"))
```

| Second round | Rupees sent |
|---|---|
| To a man | 9.85 |
| To a woman | 7.70 |
| Difference, village and interviewer held equal | -1.90 (interval -3.5 to -0.3) |

The paper has the same difference, -1.90, with the same standard error, 0.83.

### Draw the lot again

Could such a gap come by chance? Let the computer decide anew which 22 of the 44 names are women, 9,999 times. We mix names and not senders, because everyone who draws the same name gets the same treatment.

```python
rng = np.random.default_rng(1)
sex = d.groupby("name").woman.first()
real, draws = effect("after")[0], []
for i in range(9999):
    d["woman"] = d.name.map(pd.Series(rng.permutation(sex.to_numpy()), index=sex.index))
    draws.append(effect("after")[0])
print("New draws with a gap as large:", round(100 * np.mean(np.abs(draws) >= abs(real)), 1), "%")
d["woman"] = d.name.map(sex)
```

About 2.5% of the new draws give a gap as large. That is rare. It looks solid. But go on.

### Look at the time before

A lot should make two groups that are alike on average. Check it with the best number you have: what the same people did before. In the first round nobody knew a name.

```python
show("Before the name", effect("before"))
```

It prints -1.48 (interval -3.1 to +0.2). The people who later drew a woman had already sent less. The name cannot have caused that, because it came later. The draw was blind, so chance is the likely reason. The gap is not clear by itself, but it is almost as large as the main result.

### Hold the time before equal

Now compare people who sent the same amount in the first round.

```python
show("After, with before held equal", effect("after", "before"))
```

| Gap in rupees | Result |
|---|---|
| After the name | -1.90 (-3.5 to -0.3) |
| Before the name | -1.48 (-3.1 to +0.2) |
| After, with before held equal | -1.08 (-2.5 to +0.3) |

The effect is smaller and not clear any more. It is not proof that there is no effect: the interval still holds -1.90, and also zero.

How do steps 3 and 5 fit together? Step 3 asks how rare such a gap is over all possible draws. Step 5 uses what we know about this one draw. Both are fair. When they differ, report both.

## What you need

- **Python** with pandas and numpy.
- **The full script:** [replicate.py](https://github.com/CozyParker/replication-series/blob/main/guides/replicate-look-before-the-draw/replicate.py), which holds all the code on this page. It runs in about ten seconds.

## Limits

- The paper compares the traits of the senders, and they are alike. It does not discuss the first-round amounts. [Our replication]({{url:trust-in-women-india}}) says more, also about the paper's other results.
- Before the second round, people heard statements about the role of men or women. The effect is of names and statements together.
- Decide what to hold equal before you see the results. We had planned this check. If you try many and show one, you can get almost any answer.
- One region, 472 people, small sums.
- We read the article through a web tool. [We grade the main number Exact]({{url:method}}), which is about the match only.

## Sources

- Mehrotra, R., "Stereotypes or prejudice: Behavioral evidence of gender discrimination from rural India", Journal of Behavioral and Experimental Economics 122, 102556, 2026. https://doi.org/10.1016/j.socec.2026.102556.
- The same author, replication package, Zenodo. CC BY 4.0 (Creative Commons Attribution). https://zenodo.org/records/17109143.

Claude, an AI (artificial intelligence) model, wrote the code and drafted this guide. No person has checked the numbers.
