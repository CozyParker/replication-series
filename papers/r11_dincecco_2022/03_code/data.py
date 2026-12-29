"""Loads the authors' district file and applies the sample rule. Set R11_RAW to the folder with conflictexposure.dta."""
import os, pathlib, numpy as np, pandas as pd
RAW = pathlib.Path(os.environ.get('R11_RAW', '.')); OUT = pathlib.Path(__file__).parent.parent / '04_outputs'; OUT.mkdir(exist_ok=True)
GEO = 'latitude_gadm longitude_gadm altit nprug precip ramank dryrice wrice wheat kmal'.split()
ISL = ['Nicobar Islands', 'South Andaman', 'North and Middle Andaman', 'Lakshadweep']
X, Y, POP, ST = 'Land_250_1757', 'lnlights_001', 'lnpdgpd1990', 'state_gadm'
def load():
    d = pd.read_stata(RAW / 'conflictexposure.dta', convert_categoricals=False)
    d = d[~d.district_gadm.isin(ISL)].copy()
    d['indirect'] = 1 - d.britdum
    return d
