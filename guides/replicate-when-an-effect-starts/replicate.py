"""When does an effect start? Derksen, Kerwin, Ordaz Reynoso and Sterck (2025). Put analysis_data.csv next to this file."""
# 1. Read the file: one row per man
import numpy as np, pandas as pd
d = pd.read_csv("analysis_data.csv", encoding="utf-8-sig")
group = d.treatment.map({0: "no offer", 1: "stake", 2: "appointment", 3: "both"})
print(group.value_counts())

# 2. Match the paper: the difference between two shares, with its standard error
def effect(tested):
    a, b = tested[group == "appointment"], tested[group == "no offer"]
    error = np.sqrt(a.var(ddof=0) / len(a) + b.var(ddof=0) / len(b))
    return a.mean(), b.mean(), a.mean() - b.mean(), error
def show(name, tested):
    a, b, gap, error = effect(tested)
    print(f"{name}: {a:.1%} and {b:.1%}, difference {100*gap:.1f} points, from {100*(gap-1.96*error):.1f} to {100*(gap+1.96*error):.1f}")
show("Whole study", d.h_test == 1)

# 3. Count the days from the survey to the test
day = lambda c: pd.to_datetime(d[c], format="%d-%b-%y")
wait = (day("h_test_date") - day("date_interview")).dt.days
tested_by = lambda k: (d.h_test == 1) & (wait <= k)

# 4. Run the same comparison again for each point in time, chosen before looking
for k in (14, 30):
    show(f"Within {k} days", tested_by(k))

# 5. The trap: the average wait of those who tested
print(wait[d.h_test == 1].groupby(group).mean().round(1))
