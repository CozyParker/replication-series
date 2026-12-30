# Rebuild one number of Singh (2024), then ask if a single school's score can be trusted.
# Data: https://zenodo.org/records/10727363 (CC BY 4.0). Put the four .dta files named below beside this file.

# 1. Get the data
import numpy as np, pandas as pd

score, cols = "math_per_common", ["StudentID", "an_schcd", "math_per_common"]
load = lambda f, more=[]: pd.read_stata(f + ".dta", convert_categoricals=False, columns=cols + more)
paper = load("ap_paper_pooled", ["setType"])
paper = paper[paper.setType.fillna(0) != 0].assign(paper=1)              # pupils who sat the test
tablet = load("ap_tablet_pooled").assign(paper=0)
retest = load("ap_retest_pooled", ["Class"]).query("Class == 4")
print(len(paper), "paper,", len(tablet), "tablet,", len(retest), "retest rows")

# 2. Match the two scores of each pupil
for d in (paper, tablet, retest):
    d["id"] = pd.to_numeric(d.StudentID, errors="coerce")
second = retest[retest.id.notna()].drop_duplicates("id").set_index("id")[score]
d = pd.concat([paper, tablet])
d["official"], d["retest"] = d[score], d.id.map(second)
d = d.dropna(subset=["official", "retest"])
d["gap"] = d.official - d.retest
print(len(d), "pupils with both scores")

# 3. Compare the gaps
gap = d.groupby("paper").gap.mean()
print("tablet:", round(gap[0], 2), " paper:", round(gap[1], 2), " difference:", round(gap[1] - gap[0], 2))

# 4. Count groups, not pupils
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

# 5. Look at single schools
s = d.groupby("an_schcd").agg(gap=("gap", "mean"), official=("official", "mean"), retest=("retest", "mean"), paper=("paper", "first"), pupils=("gap", "size"))
s = s[s.pupils >= 5]
for k, name in ((1, "paper"), (0, "tablet")):
    x = s[s.paper == k]
    print(name, len(x), "schools: too high by 10+", (x.gap > 10).sum(), " too low by 10+", (x.gap < -10).sum(), " link", round(x.official.corr(x.retest), 2))
