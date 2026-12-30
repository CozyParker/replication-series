## Steps

### Get the paper and the data

The paper is in the [Economic Journal](https://doi.org/10.1093/ej/ueae077) (2025). A free version from 2024 is in the authors' package. The authors met 1,232 men in bars in Zomba, Malawi. A lot decided who was offered an appointment for a free test for HIV (human immunodeficiency virus).

Download the package from [Zenodo](https://zenodo.org/records/13145316). It is one zip file of 3.3 MB (megabytes), free, with no account. You need one file: `analysis_data.csv`. It has one row per man and no names. It holds answers about health, so keep it on your own computer.

```python
import numpy as np, pandas as pd
d = pd.read_csv("analysis_data.csv", encoding="utf-8-sig")
group = d.treatment.map({0: "no offer", 1: "stake", 2: "appointment", 3: "both"})
print(group.value_counts())
```

It prints the four groups: 329 men with an appointment, 307 with both offers, 301 without an offer, 295 with money at stake.

### Match the paper's number

The offers were dealt by lot. So the difference between two shares is the effect of the offer. All men in a group count, also those who said no to the appointment.

```python
def effect(tested):
    a, b = tested[group == "appointment"], tested[group == "no offer"]
    error = np.sqrt(a.var(ddof=0) / len(a) + b.var(ddof=0) / len(b))
    return a.mean(), b.mean(), a.mean() - b.mean(), error
def show(name, tested):
    a, b, gap, error = effect(tested)
    print(f"{name}: {a:.1%} and {b:.1%}, difference {100*gap:.1f} points, from {100*(gap-1.96*error):.1f} to {100*(gap+1.96*error):.1f}")
show("Whole study", d.h_test == 1)
```

It prints 26.4% and 11.3%, a difference of 15.1 points, from 9.2 to 21.1. That is the paper's Table 2, column 1 (0.151). With the paper's controls it is 15.9 points.

### Count the days

For each man who took the test, count the days from the survey to the test.

```python
day = lambda c: pd.to_datetime(d[c], format="%d-%b-%y")
wait = (day("h_test_date") - day("date_interview")).dt.days
tested_by = lambda k: (d.h_test == 1) & (wait <= k)
```

`tested_by(14)` is true for a man who took the test within 14 days, and false for every other man.

### Run it again for each point in time

```python
for k in (14, 30):
    show(f"Within {k} days", tested_by(k))
```

| Tested within | Appointment | No offer | Difference, points |
|---|---|---|---|
| 14 days | 9.7% | 10.0% | -0.2 (-4.9 to 4.4) |
| 30 days | 20.1% | 11.0% | 9.1 (3.5 to 14.7) |
| the end of the study | 26.4% | 11.3% | 15.1 (9.2 to 21.1) |

The last row is step 2. After two weeks there is nothing to see. A study that stopped there would have found no effect. That makes sense: men could choose a day weeks ahead.

### Avoid the trap

It is tempting to compare how long men took.

```python
print(wait[d.h_test == 1].groupby(group).mean().round(1))
```

Men with an appointment took 23 days on average, men without an offer 6 days. That does not mean that an appointment makes a man slower. The average is taken only over men who took the test, and an appointment brings in men who would not have come at all in this time. So the two averages are over different kinds of men. Keep all men in, as in step 4.

The authors make this comparison too (their Figure 5), for another question. They use it to study how appointments work, for example through the call two days before, and not to measure the effect of the offer. For that they keep all men in, as we do here.

## What you need

- **Python** with pandas and numpy.
- **The full script:** [replicate.py](https://github.com/CozyParker/replication-series/blob/main/guides/replicate-when-an-effect-starts/replicate.py), which holds all the code on this page. It runs in about a second.

## Limits

- The count stops in late September 2019. Men met last were followed for about 64 days, men met first for about 98. We cannot see if men without an offer took the test later.
- Only tests at the 11 clinics that the team could link to a man count.
- Each interval stands for one point in time. If you look at many points and pick the best, you fool yourself. We had planned to look at 14, 30 and 60 days before we saw any result. At 60 days it is 13.0 points.
- [Our replication]({{url:does-an-appointment-get-men-tested}}) says more on the study.
- [We grade the main number Exact]({{url:method}}), which is about the match only.

## Sources

- Derksen, L., Kerwin, J., Ordaz Reynoso, N. and Sterck, O., "Healthcare Appointments as Commitment Devices", Economic Journal 135(665), 81-118, 2025. https://doi.org/10.1093/ej/ueae077. We read the manuscript of June 2024 in the package.
- The same authors, replication package, Zenodo, CC BY 4.0 (Creative Commons Attribution). https://zenodo.org/records/13145316.

Claude, an AI (artificial intelligence) model, wrote the code and drafted this guide. No person has checked the numbers.
