"""Apply the sample rules to the project file, log the count after each, and build the project variables."""
import numpy as np, pandas as pd
import config as c
c.CLEAN.mkdir(parents=True, exist_ok=True); c.OUT.mkdir(exist_ok=True)
num = lambda s: pd.to_numeric(s.astype(str).str.replace(",", ""), errors="coerce")
d = pd.read_stata(c.RAW / "ppi_improved_v2.dta", convert_categoricals=False)
keep = ["obs", "Projectname", "Segment", "country", "countrycode", "Region", "SubtypeofPPI", "Technology", "Primarysector", "CapacityType", "AwardMethod",
        "SponsorsCountry", "DirectGovtSupport", "IndirectGovtSupport", "MultiLateralSupport", "ProjectBanks", "UnsolicitedProposal",
        "GDPcapita", "CreditPrivate"]
x = d[keep].copy()
x["country"] = x.country.str.strip()
x["year"] = num(d.time).fillna(num(d.Financialclosureyear))
x["share"], x["investment"], x["capacity"] = num(d.PercentPrivate), num(d.TotalInvestment), num(d.Capacity)
x["TypePPP10"] = x.SubtypeofPPI.map(c.TYPE10)
log = [("full file", len(x), x.country.nunique())]
def rule(name, mask):
    global x
    x = x[mask(x)].copy(); log.append((name, len(x), x.country.nunique()))
rule("energy and renewable", lambda x: x.Primarysector.eq("Energy") & x.Technology.str.contains("|".join(c.TECH)))
rule("years", lambda x: x.year.between(*c.YEARS))
rule("contract type on scale", lambda x: x.TypePPP10.notna())
rule("no coal, gas or diesel", lambda x: ~x.Technology.str.contains("Diesel|Natural|Coal"))
rule("share and investment above zero", lambda x: (x.share > 0) & (x.investment > 0))
rule("capacity above zero", lambda x: x.capacity > 0)
pd.DataFrame(log, columns=["rule", "projects", "countries"]).to_csv(c.OUT / "sample_log.csv", index=False)

t = x.TypePPP10
x["LogPI"] = np.log(x.share * x.investment)
x["TypePPP3"] = np.where(t <= 2, 1, np.where(t <= 5, 2, 3))
x["TypePPP10D"], x["TypePPP10I"] = np.log(t), 1 + np.log(12) - np.log(13 - t)
x["LogCap"] = np.log(x.capacity)
x["D97_02"], x["D03_08"], x["D09_13"] = (x.year.between(a, b).astype(int) for a, b in ((1997, 2002), (2003, 2008), (2009, 2013)))
first = x.Technology.map(lambda s: min((s.find(k), v) for k, v in c.TECH.items() if k in s)[1])  # first technology listed
for v in c.TECH.values(): x[v] = (first == v).astype(int)
america = x.Region.str.startswith("Latin")
africa = x.Region.str.startswith("Sub-Saharan") | x.country.isin(c.NORTH_AFRICA)
europe, oceania = x.country.isin(c.EUROPE), x.country.isin(c.OCEANIA)
x["DAmerica"], x["DEurope"] = america.astype(int), europe.astype(int)
x["DAsia"] = (~(america | africa | europe | oceania)).astype(int)
given = lambda s: (~s.isin(["", "No", "N/A", "Not Available", "Not Applicable"])).astype(int)
x["DirectNeg"] = x.AwardMethod.eq("Direct negotiation").astype(int)
x["Local"] = [int(a.lower() in str(b).lower()) for a, b in zip(x.country, x.SponsorsCountry)]
x["DirectGovSupport"], x["IndirectGovSupport"] = given(x.DirectGovtSupport), given(x.IndirectGovtSupport)
x["MDB"], x["WB"] = given(x.MultiLateralSupport), given(x.ProjectBanks)   # WB: any bank listed, as in the paper
wbg = "IBRD|IDA|IFC|MIGA|World Bank"
x["WB_named"] = (x.MultiLateralSupport.str.contains(wbg) | x.ProjectBanks.str.contains(wbg)).astype(int)  # alternative definition
x["Unsolicited"] = x.UnsolicitedProposal.eq("Yes").astype(int)
x["GDPpercap"] = np.log(x.GDPcapita)
x.to_parquet(c.CLEAN / "projects.parquet", index=False)
print(pd.DataFrame(log).to_string(index=False, header=False))
