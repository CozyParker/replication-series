"""Rebuilds the main result of Taguchi and Yasumura (2021) from two free files.
Usage: python replicate.py <PPI .dta file> <WEOApr2021all file>      Needs pandas, numpy, statsmodels."""
import sys
import numpy as np, pandas as pd, statsmodels.api as sm

# Step 2. Build the sample
d = pd.read_stata(sys.argv[1])
bank = d["MultiLateralSupport"].astype(str).str.strip()
p = pd.DataFrame({
    "country": d["country"], "iso": d["countrycode"], "name": d["Projectname"].str.strip().str.lower(),
    "year": d["Financialclosureyear"].astype(int),
    "size": pd.to_numeric(d["TotalInvestment"], errors="coerce"),
    "bank": (~bank.isin(["No", "", "nan"])).astype(int),
})
p = p[p["year"].between(1996, 2020) & p["size"].notna()]
print(len(p), p["bank"].sum())                                   # 8186 1159

w = pd.read_csv(sys.argv[2], sep="\t", encoding="latin-1", dtype=str)
w = w.melt(["ISO", "WEO Subject Code"], [str(y) for y in range(1996, 2020)], "year", "value")
w["value"] = pd.to_numeric(w["value"].str.replace(",", ""), errors="coerce")
w = w.pivot_table(index=["ISO", "year"], columns="WEO Subject Code", values="value").reset_index()
w["year"] = w["year"].astype(int) + 1                            # last year's economy, this year's project
w["exchange"] = w["NGDP"] / w["NGDPD"]
w["ISO"] = w["ISO"].replace({"UVK": "XKX", "WBG": "PSE"})        # Kosovo, West Bank and Gaza
p = p.merge(w, left_on=["iso", "year"], right_on=["ISO", "year"], how="left")

# Step 3. Check the sample
X = pd.DataFrame({"bank": p["bank"], "gdp": np.log(p["NGDPD"]), "income": np.log(p["NGDPDPC"]),
                  "inflation": p["PCPIPCH"], "exchange": np.log(p["exchange"]), "budget": p["GGXCNL_NGDP"]})
use = X.notna().all(axis=1) & (p["size"] >= 1)
p, X = p[use].reset_index(drop=True), X[use].reset_index(drop=True)
X = sm.add_constant(X.join(pd.get_dummies(p["year"], drop_first=True, dtype=float).add_prefix("y")))
print(len(p))                                                    # 7550

# Step 4. Run the model both ways
def poisson(y, X, country):
    return sm.GLM(y, X, family=sm.families.Poisson()).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(country)[0]})
dollars, logs = poisson(p["size"], X, p["country"]), poisson(np.log(p["size"]), X, p["country"])
print(round(dollars.params["bank"], 3), round(logs.params["bank"], 3))      # 0.212 0.145

# Step 5. Stress it
once = p.sort_values("year", kind="stable").drop_duplicates(["country", "name"]).index
r = poisson(p.loc[once, "size"], X.loc[once], p.loc[once, "country"])
print(len(once), round(r.params["bank"], 3), round(r.pvalues["bank"], 3))   # 6652 0.255 0.042
own = X.join(pd.get_dummies(p["country"], drop_first=True, dtype=float))
r = poisson(p["size"], own, p["country"])
print(round(r.params["bank"], 3), round(r.pvalues["bank"], 3))              # 0.172 0.141
