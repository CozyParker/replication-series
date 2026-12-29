# Rebuild one group of answers of Grewenig, Lergetporer and Werner, then test if the effect lasts.
# Data: https://zenodo.org/records/18024108 (CC BY 4.0). Put the two .dta files named below beside this file.

# 1. Get the data
import numpy as np, pandas as pd

first = pd.read_stata("Hauptbefragung_zumKunden_mitBIK_weighted.dta", convert_categoricals=False)
first = first[first.weight.notna()]                       # the authors' 2,000 people
later = pd.read_stata("ifo Nachbefragung.dta", convert_categoricals=False)
later = later[~later.i_TID.duplicated(keep=False)]
print(len(first), "people,", first.i_TID.isin(later.i_TID).sum(), "came back")

# 2. Match the number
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

# 3. Keep the same people
d["later"] = d.id.map(later.set_index("i_TID").fq03di1p.pipe(answer) - 1) * 10
same = d[d.later.notna()].copy()
print("came back: control", round(100 * d.later.notna()[~d.treated].mean(), 1), "%  treated", round(100 * d.later.notna()[d.treated].mean(), 1), "%")

# 4. Test the change itself
same["change"] = same.later - same.hours
for y, name in (("hours", "first answer"), ("later", "weeks later"), ("change", "change")):
    print("same people,", name + ":", compare(same, y))

# 5. Change the comparison
told = first.set_index("i_TID").abcd.isin([1, 3])         # groups that heard the numbers
only_guess = first.set_index("i_TID").abcd == 2           # group that only had to guess them
same["told"], same["guess"] = same.id.map(told), same.id.map(only_guess)
a = same.assign(treated=same.told)
b = a[~a.guess]
print("told against all others, change:", compare(a, "change"))
print("told against control only, change:", compare(b, "change"))
