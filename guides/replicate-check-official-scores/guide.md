## Steps

### Get the paper and the data

The paper is in the Economic Journal (2024). The working paper of 2020 is free at the [RISE Programme](https://riseprogramme.org/sites/default/files/2020-11/RISE_WP-042-Singh.pdf) (Research on Improving Systems of Education). In one district of Andhra Pradesh, pupils of Class 4 took an official test in 2019. Chance decided which groups of schools took it on paper, given by their own staff, and which on tablets, brought by a person from outside the school. In 117 schools an independent team then tested the same pupils again, on paper (120 were drawn for this).

The number to match is 19.73: how many more points the official maths score overstates in paper schools than in tablet schools.

Download the author's package from [Zenodo](https://zenodo.org/records/10727363). It is one zip file of 57 MB (megabytes), free, with no account. You need four files from its folder `Data/Raw_data`. They hold answers of single pupils. Keep them on your computer, and publish only results for groups.

```python
import numpy as np, pandas as pd

score, cols = "math_per_common", ["StudentID", "an_schcd", "math_per_common"]
load = lambda f, more=[]: pd.read_stata(f + ".dta", convert_categoricals=False, columns=cols + more)
paper = load("ap_paper_pooled", ["setType"])
paper = paper[paper.setType.fillna(0) != 0].assign(paper=1)              # pupils who sat the test
tablet = load("ap_tablet_pooled").assign(paper=0)
retest = load("ap_retest_pooled", ["Class"]).query("Class == 4")
print(len(paper), "paper,", len(tablet), "tablet,", len(retest), "retest rows")
```

It prints 12,746 paper rows, 26,215 tablet rows and 2,162 rows of the second test (called "retest" in the code).

### Match the two scores

Each pupil has a number. Use it to put the two scores side by side. The gap is the official score minus the second one, in percent of the questions that all booklets share.

```python
for d in (paper, tablet, retest):
    d["id"] = pd.to_numeric(d.StudentID, errors="coerce")
second = retest[retest.id.notna()].drop_duplicates("id").set_index("id")[score]
d = pd.concat([paper, tablet])
d["official"], d["retest"] = d[score], d.id.map(second)
d = d.dropna(subset=["official", "retest"])
d["gap"] = d.official - d.retest
print(len(d), "pupils with both scores")
```

1,650 pupils have both maths scores. Rows without a pupil number are lost here: 25% of the rows of the second test in paper schools, and 13% in tablet schools. Always count what you lose.

### Compare the gaps

```python
gap = d.groupby("paper").gap.mean()
print("tablet:", round(gap[0], 2), " paper:", round(gap[1], 2), " difference:", round(gap[1] - gap[0], 2))
```

| Maths | Official minus second test |
|---|---|
| Tablet schools | -2.67 |
| Paper schools | +17.06 |
| Difference | 19.73 |

The author's table has the same difference, 19.73.

Why compare two kinds of schools at all? Pupils may learn or forget between the two tests. The second test may be easier or harder. If this is the same in both kinds of schools, the difference takes it out.

### Count groups, not pupils

Chance did not choose single pupils. It chose groups of neighbouring schools. Pupils in one group are alike, so 880 pupils do not tell you 880 separate things.

```python
schools = pd.read_stata("sch_info.dta", convert_categoricals=False)
d["group"] = d.an_schcd.astype(float).map(schools.set_index(schools.an_schcd.astype(float)).Cluster)

def interval(rows):                                       # mean gap, 95% interval from whole groups
    e = (rows.gap - rows.gap.mean()).groupby(rows.group).sum()
    n, k = len(rows), len(e)
    se = np.sqrt((e ** 2).sum() * k / (k - 1)) / n
    pupils = rows.gap.std() / np.sqrt(n)
    return f"{rows.gap.mean():+.1f}, {k} groups, standard error {se:.2f} (counting pupils: {pupils:.2f})"

print("tablet:", interval(d[d.paper == 0]))
print("paper: ", interval(d[d.paper == 1]))
```

| Maths | Gap | Standard error, groups | Standard error, single pupils |
|---|---|---|---|
| Tablet schools, 29 groups | -2.7 | 4.32 | 0.95 |
| Paper schools, 18 groups | +17.1 | 1.04 | 0.78 |

Count single pupils, and you would say that tablet scores are clearly too low. Count groups, and that is not clear: the 95% interval runs from -11.5 to +6.2. The small standard error is more than four times too small.

Two of the 1,650 pupils are matched to schools that were not drawn for the second test, most likely through wrong pupil numbers. Each adds one group. Without them there are 28 tablet and 17 paper groups, and the difference is 19.71.

### Look at single schools

An average close to zero can mean two things. Every school is about right. Or some are far too high and others far too low.

```python
s = d.groupby("an_schcd").agg(gap=("gap", "mean"), official=("official", "mean"), retest=("retest", "mean"), paper=("paper", "first"), pupils=("gap", "size"))
s = s[s.pupils >= 5]
for k, name in ((1, "paper"), (0, "tablet")):
    x = s[s.paper == k]
    print(name, len(x), "schools: too high by 10+", (x.gap > 10).sum(), " too low by 10+", (x.gap < -10).sum(), " link", round(x.official.corr(x.retest), 2))
```

| Maths, schools with five or more matched pupils | Paper | Tablet |
|---|---|---|
| Schools | 49 | 49 |
| More than 10 points too high | 38 | 10 |
| More than 10 points too low | fewer than 5 | 20 |
| Link of the two scores between schools (1 = perfect) | 0.53 | 0.15 |

With tablets, the errors go both ways and cancel out. So the average is close, but the score of one school may not be. Schools of the same group tend to be off in the same direction. That is one more reason to count groups in step 4. The link looks weaker with tablets, but the difference between 0.53 and 0.15 is not clear (interval -0.79 to +0.08). So do not say that tablets rank schools worse.

## What you need

- **Python** with pandas and numpy.
- **The full script:** [replicate.py](https://github.com/CozyParker/replication-series/blob/main/guides/replicate-check-official-scores/replicate.py), which holds all the code on this page. It runs in a few seconds.

## Limits

- The second test is not perfect either. It was on another day, and some pupil numbers may be wrong. Read the single schools as a warning, not as proof about any one school.
- The look at single schools is ours, and we added it after we had seen the results. It is not in the author's tables.
- Pupils in paper schools also did better in the second test, by 10 points in maths. We cannot prove why. [Our replication]({{url:school-scores-paper-or-tablet}}) says more.
- One district, one year, maths only on this page.
- Counts of schools below five are not shown here. The script prints them for you. Do not publish them.
- The match is with the author's result tables in the package. We could not open the journal's page. [We grade it Exact]({{url:method}}).

## Sources

- Singh, A., "Improving Administrative Data at Scale: Experimental Evidence on Digital Testing in Indian Schools", Economic Journal 134(661): 2207-2223, 2024. Working paper of 2020: https://riseprogramme.org/sites/default/files/2020-11/RISE_WP-042-Singh.pdf.
- The same author, replication package, Zenodo. CC BY 4.0 (Creative Commons Attribution). https://zenodo.org/records/10727363.

Claude, an AI (artificial intelligence) model, wrote the code and drafted this guide. No person has checked the numbers.
