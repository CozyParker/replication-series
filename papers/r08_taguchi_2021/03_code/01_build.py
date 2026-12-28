"""Raw files -> 02_data/clean/analysis.parquet, and 04_outputs/sample_check.csv"""
import csv, hashlib, json
import numpy as np, pandas as pd
import config as c
for f, (h, _) in c.RAW_FILES.items():
    assert hashlib.sha256((c.RAW / f).read_bytes()).hexdigest() == h, f
c.CLEAN.mkdir(exist_ok=True); c.OUT.mkdir(exist_ok=True)
d = pd.read_stata(c.RAW / "ppi_improved_v2.dta")
s = d.MultiLateralSupport.astype(str).str.strip()
x = pd.DataFrame({"country": d.country, "iso": d.countrycode, "year": d.Financialclosureyear.astype(int), "name": d.Projectname.astype(str).str.strip(),
                  "sector": d.Primarysector, "type": d.TypeofPPI, "region": d.Region, "income": d.IncomeGroup, "support_text": s,
                  "inv": pd.to_numeric(d.TotalInvestment.astype(str).str.replace(",", ""), errors="coerce")})
x["blank"] = s.isin(["", "nan", "None"]).astype(int)
x["mdb"] = (~s.isin(["No", "", "nan", "None"])).astype(int)
x = x[x.year.between(*c.YEARS) & x.inv.notna()].reset_index(drop=True)
w = pd.read_csv(c.RAW / "weoapr2021all.xls", sep="\t", encoding="latin-1", dtype=str, quoting=csv.QUOTE_MINIMAL)
w = w[w["ISO"].notna() & w["WEO Subject Code"].isin(["NGDP", "NGDPD", "NGDPDPC", "PCPIPCH", "GGXCNL_NGDP"])]
yr = [str(y) for y in range(1995, 2021)]
w = w.melt(["ISO", "WEO Subject Code"], yr, "y", "v")
w["v"] = pd.to_numeric(w.v.str.replace(",", ""), errors="coerce")
w = w.pivot_table(index=["ISO", "y"], columns="WEO Subject Code", values="v").reset_index()
w["year"] = w.y.astype(int) + 1  # controls are lagged one year
w["exr"] = w.NGDP / w.NGDPD      # period-average exchange rate implied by the two GDP series
w = w.rename(columns={"ISO": "iso", "NGDPD": "gdp", "NGDPDPC": "ypc", "PCPIPCH": "inf", "GGXCNL_NGDP": "gbl"})
fix = {"XKX": "UVK", "PSE": "WBG"}
x["weo"] = x.iso.replace(fix)
x = x.merge(w[["iso", "year", "gdp", "ypc", "inf", "exr", "gbl"]].rename(columns={"iso": "weo"}), on=["weo", "year"], how="left")
cr = json.load(open(c.RAW / "wb_private_credit_1995_2020.json"))[1]
cr = pd.DataFrame([(r["countryiso3code"], int(r["date"]) + 1, r["value"]) for r in cr if r["value"] is not None], columns=["iso", "year", "credit"])
x = x.merge(cr, on=["iso", "year"], how="left")
for v in ("gdp", "ypc", "exr"): x["ln_" + v] = np.log(x[v])
x["ln_inv"] = np.log(x.inv)
x["complete95"] = x[c.CONTROLS].notna().all(axis=1)          # IMF data from 1995
x["complete"] = x.complete95 & (x.year > c.YEARS[0])         # IMF data from 1996: matches the paper's Table 4 maxima
x["proj"] = x.country + "|" + x["name"].str.lower()
x.to_parquet(c.CLEAN / "analysis.parquet")
big = x[x.inv >= c.MIN_INVESTMENT]
mine = {"rows": len(x), "countries": x.country.nunique(), "supported": x.mdb.sum(), "mean_investment": x.inv.mean(), "mean_investment_supported": x[x.mdb == 1].inv.mean(),
        "obs_ppi": len(big), **{"obs_" + v: x[x.year > c.YEARS[0]][v].notna().sum() for v in ("gdp", "ypc", "inf", "exr", "gbl")},
        "obs_regression": int(big.complete.sum())}
r = pd.DataFrame([(k, v, round(float(mine[k]), 1), round(100 * (float(mine[k]) / v - 1), 2)) for k, v in c.PAPER_COUNTS.items()], columns=["check", "paper", "ours", "gap_percent"])
r.to_csv(c.OUT / "sample_check.csv", index=False); print(r.to_string(index=False))
print("all complete", x.complete.sum()); print(x[["gdp", "ypc", "inf", "exr", "gbl"]].describe().round(2).to_string())
print("countries without WEO GDP:", x[x.gdp.isna()].country.value_counts().to_dict())
print("missing gbl:", x[x.gbl.isna()].country.value_counts().head(12).to_dict())
