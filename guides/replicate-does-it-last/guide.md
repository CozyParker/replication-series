## Steps

### Get the paper and the data

The paper is forthcoming in the Economic Journal. The working paper of 2020 is free at the [University of Munich](https://epub.ub.uni-muenchen.de/74220/1/259.pdf). In Germany, 2,000 people aged 14 to 17 answered a survey. Chance put them in four groups. One had to guess how many of 100 adults think that mothers of young children should work less. One was told the number (91). One got both. One was shown nothing: the control group.

Then all of them were asked how many hours a week they would like to work at age 30 with a child aged 1 to 6. Two to five weeks later, they were asked again.

The number to match is in Table 1: girls in the control group want 23.84 hours.

Download the authors' package from [Zenodo](https://zenodo.org/records/18024108). It is one zip file of 7.1 MB (megabytes), free, with no account. You need two files from its folder `data`. They hold answers of single young people. Keep them on your computer, and publish only results for groups.

```python
import numpy as np, pandas as pd

first = pd.read_stata("Hauptbefragung_zumKunden_mitBIK_weighted.dta", convert_categoricals=False)
first = first[first.weight.notna()]                       # the authors' 2,000 people
later = pd.read_stata("ifo Nachbefragung.dta", convert_categoricals=False)
later = later[~later.i_TID.duplicated(keep=False)]
print(len(first), "people,", first.i_TID.isin(later.i_TID).sum(), "came back")
```

It prints 2,000 people, and 1,319 who came back.

### Match the number

Each group had its own version of the question, so the answers stand in four columns. The code puts them together.

```python
answer = lambda q: pd.to_numeric(q, errors="coerce")
hours = sum((answer(first[f"FQ03{v}"]) - 1).where(first.abcd == k, 0) * 10 for k, v in enumerate("abcd", 1))
d = pd.DataFrame({"girl": first.s01 == 1, "treated": first.abcd != 4, "hours": hours, "id": first.i_TID})
girls = d[d.girl]
print("girls:", len(girls), " control group:", round(girls.hours[~girls.treated].mean(), 2))

def compare(rows, y):                                     # difference, standard error, 95% interval
    a, b = rows[y][rows.treated], rows[y][~rows.treated]
    gap, se = a.mean() - b.mean(), np.sqrt(a.var() / len(a) + b.var() / len(b))
    return f"{gap:+.2f} ({se:.2f}), from {gap - 1.96 * se:+.2f} to {gap + 1.96 * se:+.2f}"

print("girls, first answer:", compare(girls, "hours"))
```

There are 1,164 girls, and those in the control group want 23.84 hours. The working paper has the same number. Treated girls (any of the three other groups) want 2.51 hours less. The paper's -2.61 also holds 13 characteristics equal. We leave that out here.

### Keep the same people

Only two in three came back. If you compare the first answers of all 2,000 with the later answers of 1,319, you mix two things: time, and who came back. So use the first answers of the 1,319 only.

```python
d["later"] = d.id.map(later.set_index("i_TID").fq03di1p.pipe(answer) - 1) * 10
same = d[d.later.notna()].copy()
print("came back: control", round(100 * d.later.notna()[~d.treated].mean(), 1), "%  treated", round(100 * d.later.notna()[d.treated].mean(), 1), "%")
```

63.3% of the control group came back, and 66.9% of the treated groups. This difference is not clear (p = 0.14). If one group came back much less often, the test would be in trouble.

### Test the change itself

```python
same["change"] = same.later - same.hours
for y, name in (("hours", "first answer"), ("later", "weeks later"), ("change", "change")):
    print("same people,", name + ":", compare(same, y))
```

| Treated against control, 1,319 girls and boys | Hours | 95% interval |
|---|---|---|
| First answer | -2.64 | -3.81 to -1.47 |
| Weeks later | -0.67 | -1.90 to +0.56 |
| Change | +1.97 | +0.86 to +3.08 |

The second row alone does not show that the effect has shrunk. It only says that we cannot see it clearly any more. The third row is the test. Take each person's change, and compare the groups. It is clear: the effect has shrunk.

### Change the comparison

The authors ask another question. They look only at people who were told the number, and compare them with everyone else. A reminder is short by its nature, they say, so the test is about the information.

```python
told = first.set_index("i_TID").abcd.isin([1, 3])         # groups that heard the numbers
only_guess = first.set_index("i_TID").abcd == 2           # group that only had to guess them
same["told"], same["guess"] = same.id.map(told), same.id.map(only_guess)
a = same.assign(treated=same.told)
b = a[~a.guess]
print("told against all others, change:", compare(a, "change"))
print("told against control only, change:", compare(b, "change"))
```

| Change in the effect of being told the number | Hours | 95% interval |
|---|---|---|
| Against everyone else, as the authors | +0.55 | -0.46 to +1.57 |
| Against the control group only | +1.73 | +0.54 to +2.92 |

With the authors' comparison the effect does not clearly shrink. This matches their Table 3 (+0.553). Against the control group alone it does. "Everyone else" also holds the group that only had to guess. Weeks later that group gave slightly higher hours than the control group, but that is not clear.

So write down which comparison you use. Both are fair. They answer different questions.

## What you need

- **Python** with pandas and numpy.
- **The full script:** [replicate.py](https://github.com/CozyParker/replication-series/blob/main/guides/replicate-does-it-last/replicate.py), which holds all the code on this page. It runs in a few seconds.

## Limits

- The answers are hours that people aged 14 to 17 would like to work. They are not work.
- One of three people did not come back. The groups came back about equally often, but we cannot see what the others would have said.
- These are simple differences. With the 13 characteristics the numbers move a little. The change for all treated groups is then +1.94, and against the control group alone the one for the number is +1.61. [Our replication]({{url:mothers-should-work-less}}) shows them.
- The authors' finding stands: in their comparison the effect of the information lasts (-1.1 hours weeks later) and does not clearly shrink.
- The match is with the working paper of 2020. We did not read the journal's text. [We grade it Exact]({{url:method}}).

## Sources

- Grewenig, E., Lergetporer, P., Werner, K., "Gender Norms and Labor-Supply Expectations: Experimental Evidence from Adolescents", forthcoming in the Economic Journal. Working paper of 2020: https://epub.ub.uni-muenchen.de/74220/1/259.pdf.
- The same authors, replication package, Zenodo. CC BY 4.0 (Creative Commons Attribution). https://zenodo.org/records/18024108.

Claude, an AI (artificial intelligence) model, wrote the code and drafted this guide. No person has checked the numbers.
