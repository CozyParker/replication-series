"""Add Checks and RenewEneComp, one year before the project. Lists every project left without a value."""
import json
import pandas as pd
import config as c
x = pd.read_parquet(c.CLEAN / "projects.parquet")
p = pd.read_stata(c.RAW / "dpi2020.dta", convert_categoricals=False).rename(columns=str.lower)[["ifs", "year", "checks"]].copy()
p["year"] = p.year.dt.year if pd.api.types.is_datetime64_any_dtype(p.year) else pd.to_numeric(p.year)
p["Checks"] = pd.to_numeric(p.checks, errors="coerce").where(lambda v: v > 0)
p = p.assign(dpi=p.ifs.str.strip(), lag=p.year)[["dpi", "lag", "Checks"]].drop_duplicates(["dpi", "lag"])
r = pd.DataFrame([(v["countryiso3code"], int(v["date"]), v["value"]) for v in json.load(open(c.RAW / "wb_renewable_share_1995_2020.json"))[1]],
                 columns=["countrycode", "lag", "RenewEneComp"]).query("countrycode != ''")
n = len(x)
x["lag"], x["dpi"] = x.year.astype(int) - 1, x.countrycode.replace(c.DPI_CODES)
x = x.merge(p, on=["dpi", "lag"], how="left", validate="m:1").merge(r, on=["countrycode", "lag"], how="left", validate="m:1")
assert len(x) == n, "the merge changed the number of projects"
miss = x[x[["Checks", "RenewEneComp"]].isna().any(axis=1)]
print("dropped for missing country data:", miss.country.value_counts().to_dict())
x = x.drop(miss.index)
log = pd.read_csv(c.OUT / "sample_log.csv")
log = pd.concat([log[log.rule != "country data present"], pd.DataFrame([("country data present", len(x), x.country.nunique())], columns=log.columns)])
log.to_csv(c.OUT / "sample_log.csv", index=False)
x.to_parquet(c.CLEAN / "analysis.parquet", index=False)
x.select_dtypes("number").assign(country=x.country).to_csv(c.CLEAN / "analysis_for_r.csv", index=False)  # for 06_crosscheck.R
