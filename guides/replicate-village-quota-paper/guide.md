## Steps

### Get the paper and the data

The paper is in [The Journal of Politics](https://doi.org/10.1086/730746), with a [free copy](https://alyssaheinze.github.io/docs/who-actually-governs-jop.pdf) on an author's page. In rural Maharashtra, half of all village councils must elect a woman as president in each term, by lot. The study asks if these women have as much say as presidents on seats that are not reserved for a woman. The number to match is in Table F.1 of the appendix, second row: -0.105. Prominent villagers name the president as the most influential person in 63% of answers on reserved seats, against 73% on the others.

Download the authors' package from [Harvard Dataverse](https://doi.org/10.7910/DVN/HOTD5N). It is one zip file of less than 1 MB (megabyte), free, with no account. You need the two csv files in its folder `data`.

```python
import numpy as np, pandas as pd

people = pd.read_csv("notable_survey.csv")
village = pd.read_csv("group-sarpanch-gramsevak_survey.csv").set_index("r_villageid")
print(len(people), len(village))                      # 1956 320
```

### Make one number per village

About six prominent villagers answered in each village. They judge the same president, so they are not six separate pieces of evidence. Average them first.

```python
village["say"] = people.groupby("r_villageid")["sarpanch_most_influence_gp"].mean()
quota = village["reservation_women_admin"]
```

### Match the number

```python
a, b = village["say"][quota == 1], village["say"][quota == 0]
gap = a.mean() - b.mean()
se = np.sqrt(a.var() / len(a) + b.var() / len(b))
print(round(a.mean(), 3), round(b.mean(), 3), round(gap, 3), round(se, 3))   # 0.628 0.732 -0.105 0.031
```

| Named as most influential | Ours | Paper |
|---|---|---|
| Reserved for a woman | 0.628 | 0.628 |
| Not reserved for a woman | 0.732 | 0.732 |
| Gap | -0.105 | -0.105 |

### Draw the lot again

The seats were given out by lot. So ask what other draws would have shown. Shuffle which villages have the reserved seat, measure the gap, and repeat. If many shuffles give a gap as large as the real one, luck could explain it.

Seats are reserved inside administrative blocks, so shuffle inside each block, and compare inside each block. The first two digits of the village number seem to give the block. This is our reading; the codebook does not say it.

```python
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
```

Inside blocks the real gap is -0.089. Only 2 of 10,000 shuffles are as large, in either direction. Luck is a poor explanation. With another starting number for the shuffles, the count changes a little.

### Ask who is being compared

The seats that are not reserved mostly go to men. So the gap mixes the quota with the difference between women and men.

```python
group = np.where(quota == 1, "women, reserved seat", np.where(village["sarpanch_female"] == 1, "women, no quota", "men, no quota"))
print(village.groupby(group)["say"].agg(["size", "mean"]).round(3))
```

| President | Villages | Named as most influential |
|---|---|---|
| Men, no quota | 134 | 0.772 |
| Women, no quota | 39 | 0.598 |
| Women, reserved seat | 147 | 0.628 |

Women who won without a quota score about as low as women on reserved seats. There are only 39 of them, so this is a hint, not a proof. The published number follows from the files, and [we grade it Exact]({{url:method}}).

## What you need

- **Python** with pandas and numpy.
- **The full script:** [replicate.py](https://github.com/CozyParker/replication-series/blob/main/guides/replicate-village-quota-paper/replicate.py), which holds all the code on this page. It runs in a few seconds.

## Limits

- This does not show that quotas fail. Without a quota, only 23% of presidents are women.
- It is not the effect of being a woman. Women on reserved seats also differ in age, schooling and experience. [Our replication]({{url:women-village-presidents-quota}}) looks at this.
- The new draw treats all seats inside a block as equally likely to be reserved. In the file, seats reserved in the previous term are less often reserved now. Our replication holds that equal too, and the result stays.
- The study covers three districts of one state, in 2020 and 2021. The guide rebuilds one of its eight measures.

## Sources

- Heinze, A. R., Brulé, R. E., Chauchard, S. (2025), "Who Actually Governs? Gender Inequality and Political Representation in Rural India", The Journal of Politics 87(2): 819-822. https://doi.org/10.1086/730746
- Heinze, A. R., Brulé, R. E., Chauchard, S. (2024), Replication Data for: Who Actually Governs?, Harvard Dataverse. Licence: CC0 1.0 (Creative Commons Zero, no rights reserved). https://doi.org/10.7910/DVN/HOTD5N

Claude, an AI (artificial intelligence) model, wrote the code and drafted this guide. No person has checked the numbers.
