## Steps

### Get the paper and the data

The paper is in the [Economic Journal](https://doi.org/10.1093/ej/ueab086) (2022). The authors' accepted manuscript is free at the [University of Warwick](https://wrap.warwick.ac.uk/164200). It asks what happens on the days when the Federal Reserve, the central bank of the United States, meets. For 197 meeting days it has three things: how uncertain investors are about future interest rates, how far the rate decision surprised them, and how market prices moved.

Download the package from [Zenodo](https://zenodo.org/records/5566246). It is one zip file of 4.9 MB (megabytes), free, with no account. In the folder `data` you need one file: `tab4data.csv`.

```python
import numpy as np, pandas as pd
d = pd.read_csv("tab4data.csv", parse_dates=["Time"]).set_index("Time")
d = d.rename(columns={"mps": "surprise", "mpu": "uncertainty", "sp_daily": "shares", "dSVENY10": "yield10"})
d["shares"] = d.shares * 100   # percent
print(len(d), "meetings;", (d.uncertainty < 0).sum(), "times uncertainty fell")
```

It prints 197 meetings, and that uncertainty fell 160 times.

### Match the paper's number

The function `effect` says how a market price moves with one percentage point more uncertainty, with the surprise held equal, as in the paper. It gives the number with its standard error.

```python
def effect(data, outcome):
    X = np.column_stack([np.ones(len(data)), data.surprise, data.uncertainty])
    y = data[outcome].to_numpy()
    A = np.linalg.inv(X.T @ X)
    b = A @ X.T @ y
    e = y - X @ b
    V = A @ (X.T * e**2) @ X @ A
    return b[2], V[2, 2] ** 0.5
def show(label, r):
    print(f"{label}: {r[0]:.2f} (t = {r[0] / r[1]:.2f}), "
          f"from {r[0] - 1.972 * r[1]:.2f} to {r[0] + 1.972 * r[1]:.2f}")
show("Shares, all meetings", effect(d, "shares"))
```

It prints -8.66 (t = -1.75), the same as in the paper: with one point more uncertainty, shares are 8.66% lower. A typical change is only 0.025 points. The interval runs from -18.4 to +1.1, so the number is not quite clear.

### Leave out one day at a time

Drop the first day and run it again. Put it back, drop the second, and so on. That gives 197 results. If all days count about the same, all results are close to the first.

```python
without = pd.Series({day: effect(d.drop(day), "shares")[0] for day in d.index})
change = (without - effect(d, "shares")[0]).abs().sort_values(ascending=False)
print(without[change.index].round(2).head(4))
```

| Day left out | Result |
|---|---|
| None | -8.66 |
| 9 August 2011 | -3.84 |
| 17 November 1998 | -9.72 |
| 16 November 1999 | -7.78 |
| 13 August 2002 | -9.50 |

196 results lie between -9.7 and -7.8. One is far away.

### Look at that day

Do not delete it yet. Find out what happened.

```python
day = change.index[0]
print(d.loc[day, ["uncertainty", "shares"]].round(3))
print("Rank among all meetings:", int(d.uncertainty.rank()[day]), "for the fall in uncertainty,",
      int(d.shares.rank(ascending=False)[day]), "for the rise of shares")
```

Among the 197 days, it has the largest fall in uncertainty and the largest rise of shares. The Federal Reserve signalled that rates would likely stay near zero for about two years. But shares had fallen by 6.7% the day before, just after the United States lost its top credit rating. So a part of the rise may be a rebound, and not the Federal Reserve.

### Report both, and check the main result

```python
show("Shares, without that day", effect(d.drop(day), "shares"))
show("10-year yield, all meetings", effect(d, "yield10"))
show("10-year yield, without that day", effect(d.drop(day), "yield10"))
```

| For one point more uncertainty | All 197 days | Without 9 August 2011 |
|---|---|---|
| Shares, percent | -8.66 (-18.4 to +1.1) | -3.84 (-9.8 to +2.1) |
| 10-year interest rate, points | 0.68 (0.21 to 1.16) | 0.54 (0.09 to 0.99) |

The share number loses more than half. The interest rate number, the paper's main result, stays clear.

Do not just drop the day and stay silent. It is a real day. Show both numbers and say what the day does.

## What you need

- **Python** with pandas and numpy.
- **The full script:** [replicate.py](https://github.com/CozyParker/replication-series/blob/main/guides/replicate-one-day-that-counts/replicate.py), which holds all the code on this page. It runs in about a second.

## Limits

- The authors say in their introduction that their results hold without influential observations. We did not find these results in the part of the text that we could read. For the interest rate we agree.
- Shares and uncertainty also move together on thousands of ordinary days. So the link is there. What depends on one day is its size in this one table. [Our replication]({{url:do-fed-meetings-calm-markets}}) says more.
- We had planned to leave out one day at a time before we saw any result. If you only look for such days when you dislike a result, you fool yourself.
- The authors write of effects of uncertainty on prices. Our caution: both are measured over the same day, and that does not prove which one moves the other.
- The uncertainty series is taken as given. The option prices behind it are not in the package.
- We read the article through a web tool. [We grade the main number Exact]({{url:method}}), which is about the match only.

## Sources

- Bauer, M. D., Lakdawala, A. and Mueller, P., "Market-Based Monetary Policy Uncertainty", Economic Journal 132(644), 1290-1308, 2022. https://doi.org/10.1093/ej/ueab086. Accepted manuscript: https://wrap.warwick.ac.uk/164200.
- The same authors, replication package, Zenodo, CC BY 4.0 (Creative Commons Attribution). https://zenodo.org/records/5566246.
- News of the day: https://www.cbsnews.com/news/stocks-sink-then-soar-after-fed-statement/

Claude, an AI (artificial intelligence) model, wrote the code and drafted this guide. No person has checked the numbers.
