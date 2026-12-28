"""Checks behind the guide to the World Bank infrastructure project data.
Usage: python ppi_checks.py <Public-Private Partnership Database v2.dta> <output folder>
Data: Fernandez-Olmos et al. (2025), https://doi.org/10.5281/zenodo.14786273, CC BY 4.0
"""
import sys
import pandas as pd

raw, out = sys.argv[1], sys.argv[2]
d = pd.read_stata(raw, convert_categoricals=False)
d["country"] = d["country"].str.strip()
for col in ["TotalInvestment", "Capacity", "PercentPrivate"]:
    d[col] = pd.to_numeric(d[col], errors="coerce")  # "Not Available" becomes missing
d = d.sort_values("time")

key = ["country", "Projectname"]
projects = d.groupby(key, as_index=False).agg(
    rows=("obs", "size"),
    closure_year=("Financialclosureyear", "first"),
    investment=("TotalInvestment", lambda s: s.sum(min_count=1)),
    capacity=("Capacity", "last"),
)

rep = projects[projects.rows > 1]
utility = d[d.Projectname.str.contains("CEMAT")]
facts = {
    "rows": len(d),
    "projects (country and name)": len(projects),
    "countries": d.country.nunique(),
    "projects with more than one row": len(rep),
    "rows belonging to those projects": int(rep.rows.sum()),
    "of those rows, Brazil and Argentina": int(rep[rep.country.isin(["Brazil", "Argentina"])].rows.sum()),
    "rows with no investment figure": int(d.TotalInvestment.isna().sum()),
    "rows with no capacity figure": int(d.Capacity.isna().sum()),
    "rows with no award method": int(d.AwardMethod.isin(["Not Available", ""]).sum()),
    "rows where the two years differ": int((d.time.notna() & (d.time != d.Financialclosureyear)).sum()),
    "investment in 1997 by time, USD million": round(d[d.time == 1997].TotalInvestment.sum()),
    "investment in 1997 by closure year, USD million": round(d[d.Financialclosureyear == 1997].TotalInvestment.sum()),
    "CEMAT rows": len(utility),
    "CEMAT connections, all rows added (thousand)": utility.Capacity.sum(),
    "CEMAT connections, latest row (thousand)": utility.Capacity.iloc[-1],
}
pd.Series(facts, name="value").rename_axis("check").to_csv(f"{out}/ppi_facts.csv")
by = pd.DataFrame({"rows": d.groupby("country").size(), "projects": projects.groupby("country").size()})
by.sort_values("rows", ascending=False).to_csv(f"{out}/ppi_rows_and_projects_by_country.csv")
print(pd.Series(facts).to_string())
