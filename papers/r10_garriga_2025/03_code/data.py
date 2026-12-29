"""Loads Replication_ISQ_2025.dta, original format, from https://doi.org/10.7910/DVN/NWUUEY
Set R10_RAW to its folder; the file may also be called rep.dta."""
import os, sys
from pathlib import Path
import numpy as np, pandas as pd
R = Path(os.environ.get("R10_RAW", "."))
OUT = Path(__file__).resolve().parent.parent / "04_outputs"

def load():
    f = next(p for p in (R / "Replication_ISQ_2025.dta", R / "rep.dta") if p.exists())
    d = pd.io.stata.StataReader(f).read(convert_categoricals=False).sort_values(["cowcode", "year"]).reset_index(drop=True)
    assert not d.duplicated(["cowcode", "year"]).any()
    g = d.groupby("cowcode"); ok = g.year.diff() == 1
    d["D"] = 100 * d.inf_imp / (100 + d.inf_imp)
    d["pol"] = d.p_polity2.where(d.p_polity2 > 0) - 11                    # back to -10..10; four zeros are missing
    d["cpi"] = d.InflationCP.notna()
    for a, b in dict(inf_ln="l_ln", D="l_D", inf_imp="l_inf", pol="l_pol", cpi="l_cpi", lvaw_garriga2016="l_g16", lvaw_bh="l_bh", lvaw_ro="l_ro").items():
        d[b] = g[a].shift().where(ok)
    d["l_cpi"] = d.l_cpi.eq(True)
    d["cbi"] = d.ldv                                                      # the author's own lag of the index
    d["dem"] = (d.l_pol + 10) / 20
    return d

def head(d): return d.dropna(subset=["inf_ln", "cbi", "l_ln"])
