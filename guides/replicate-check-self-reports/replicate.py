"""Can you trust an answer that people give about themselves? Fiala, Garcia-Hernandez, Narula and Prakash (2025). Put WBR_Zambia.dta next to this file."""
# 1. Read the file: one row per girl
import re, numpy as np, pandas as pd, statsmodels.formula.api as smf
d = pd.read_stata("WBR_Zambia.dta", convert_categoricals=False)
d = d.dropna(subset=["base_emis_code", "treatment"])
d["bike"] = d.treatment
d["weight"] = d.w_sampling_e
print(len(d), "girls in", d.base_emis_code.nunique(), "schools")

# 2. Match the paper: days missed in the past week, with errors by school
def effect(rows, formula, name="bike"):
    s = rows.dropna(subset=[c for c in re.findall(r"\w+", formula) if c in d])
    fit = smf.wls(formula, s, weights=s.weight).fit(cov_type="cluster", cov_kwds={"groups": s.base_emis_code})
    low, high = fit.conf_int().loc[name]
    print(f"{formula}: {fit.params[name]:.2f}, from {low:.2f} to {high:.2f}, {len(s)} girls")
effect(d, "missdays ~ bike + base_days_absent")

# 3. Who gave no answer?
d["answered"] = d.missdays.notna()
for b, s in d.groupby("bike"):
    print("bicycle" if b else "no bicycle", f"{np.average(s.answered, weights=s.weight):.0%} have an answer")

# 4. Ask a second source: the school's own records for a term of 2019
effect(d, "TotalDaysMissedT12019 ~ bike + C(base_grade)")

# 5. Does the order of the questions matter?
d["absence_first"] = d.beforebikes
effect(d[d.absence_first == 1], "missdays ~ bike + base_days_absent")
effect(d[d.absence_first == 0], "missdays ~ bike + base_days_absent")
effect(d, "missdays ~ bike * absence_first + base_days_absent", "bike:absence_first")
