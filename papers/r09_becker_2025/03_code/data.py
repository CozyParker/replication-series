"""Loads the two raw files (WVS.dta and EA.dta) from https://zenodo.org/records/11491850. Set R09_RAW to their folder."""
import os, hashlib, pathlib, pandas as pd
HERE = pathlib.Path(__file__).resolve().parent.parent
RAW = pathlib.Path(os.environ.get('R09_RAW', HERE / '02_data' / 'raw'))
OUT = pathlib.Path(os.environ.get('R09_OUT', HERE / '04_outputs')); OUT.mkdir(exist_ok=True)
SHA = {'WVS.dta': '9dbd5193d553f9c9320fe855bbcaa16c4ea8e3b0fd1309097faf6b707de9ea3a',
       'EA.dta': '1dabea9b815e9b6941919d0250d1f5393a1a196c8f954c10b7102a16f1433670'}

def _read(name):
    p = RAW / name
    if hashlib.sha256(p.read_bytes()).hexdigest() != SHA[name]: raise SystemExit(f'{name}: checksum differs')
    with pd.io.stata.StataReader(p) as r:
        d = r.read(convert_categoricals=False); return d, r.variable_labels()

def _one(d, lab, prefix):
    cols = [c for c in d if c.startswith(prefix)]
    x = d[cols]; assert (x.sum(axis=1) <= 1).all()
    s = x.fillna(0).idxmax(axis=1).map({c: lab[c].split('==')[1] for c in cols})
    return s.where(x.sum(axis=1) == 1, 'none of the listed').where(x.notna().all(axis=1))

def wvs():
    d, lab = _read('WVS.dta')
    d['country'] = _one(d, lab, 'country_fe_'); d['year'] = _one(d, lab, 'year_fe_').astype(int)
    for a, b in (('religion', 'religion_fe'), ('edu', 'edu_attain_fe'), ('marital', 'marital_status_fe')):
        d[a] = _one(d, lab, b)
    d = d[[c for c in d if '_fe' not in c]]
    fl = d.select_dtypes('float32').columns; d[fl] = d[fl].astype(float)
    assert d.country.notna().all()
    return d

def atlas():
    d, _ = _read('EA.dta'); d = d[[c for c in d if '_fe' not in c]]
    fl = d.select_dtypes('float32').columns; d[fl] = d[fl].astype(float); return d
