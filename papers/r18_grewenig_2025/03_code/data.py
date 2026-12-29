"""Builds the 2,000 people from the raw survey file. R18_SOURCE is the unzipped folder 3-replication-package. No answers of single people are written to disk."""
import os, re, warnings, numpy as np, pandas as pd
warnings.filterwarnings('ignore'); SRC = os.environ['R18_SOURCE']; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '04_outputs')
CON = ['female', 'motherfulltime', 'schooling', 'highschool', 'east', 'city', 'age', 'germanborn', 'sibling', 'bothparents', 'parentsuni', 'risk', 'patience']
CX = [c + '_i' for c in CON] + [c + '_m' for c in CON]
num = lambda s: pd.to_numeric(s, errors='coerce')
def valid(s): s = num(s); return s.where(s > 0)
def hours(s): return (valid(s) - 1) * 10
def pick(d, stem, end=''):
    """each person answered only the version of the own group (a, b, c or d)"""
    out = pd.Series(np.nan, d.index)
    for k, g in enumerate('abcd', 1): out = out.where(d.abcd != k, num(d[f'{stem}{g}{end}']))
    return out
def build(everyone=False):
    raw = pd.read_stata(f'{SRC}/data/Hauptbefragung_zumKunden_mitBIK_weighted.dta', convert_categoricals=False); d = pd.DataFrame({'id': raw.i_TID, 'group': raw.abcd.map({1: 'both', 2: 'salience', 3: 'information', 4: 'control'}), 'weight': raw.weight})
    raw = raw.copy(); xl = pd.ExcelFile(f'{SRC}/data/coding_open_fields_jugend.xlsx'); code = lambda sh, c: num(raw.i_TID.map(xl.parse(sh).drop_duplicates('respid_2019').set_index('respid_2019')[c]))
    # corrections that the authors made after comments: read from their do-file, so that no answer of a person stands here
    do = open(f'{SRC}/do/data_prepare_2019_Jugend.do', encoding='utf-8', errors='replace').read(); raw['s11A1'] = num(raw.s11A1); raw['s10A2'] = num(raw.s10A2)
    for v, i in re.findall(r'replace s11=(\d+) if respid_2019==(\d+)', do): raw.loc[raw.i_TID == int(i), 's11A1'] = int(v)
    for i in re.findall(r'replace s10i2=\.a if respid_2019==(\d+)', do): raw.loc[raw.i_TID == int(i), 's10A2'] = 0
    for g in ('both', 'salience', 'information'): d[g] = (d.group == g) * 1.
    d['treat'] = (d.group != 'control') * 1.; d['info'] = d.both + d.information
    d['female'] = num(raw.s01).map({1: 1., 2: 0.}); d['age'] = 2019 - valid(raw.s02_Year)
    m = valid(raw.s10bA1); d['motherfulltime'] = (m == 1).astype(float).where(m.notna())
    s = valid(raw.s04); d['schooling'] = (s <= 15).astype(float).where(s.notna())
    a = valid(raw.s04f); a = a.where(a <= 4) + 1; o = code('another_prospect_degree', 's04a_5n'); a = (o + 1).where(o.notna(), a); b = valid(raw.s04f1); o = code('another_completed_degree', 's04b_6n'); deg = a.where(num(raw.s04f).notna(), b); deg = o.where(o.notna(), deg); deg = deg.where(deg <= 5); d['highschool'] = (deg >= 4).astype(float).where(deg.notna())
    # the authors shift the coded open answers by one step too, as the ready answers; kept for the match
    r = valid(raw.s06f); d['east'] = r.isin([3, 4, 8, 13, 14, 16]).astype(float).where(r.notna()); k = valid(raw.BIK_typ); d['city'] = (k <= 2).astype(float).where(k.notna())
    d['germanborn'] = valid(raw.s08).map({1: 1., 2: 0.}); sib = num(raw.s11A1); sib = sib.where(sib != .1); d['sibling'] = (sib >= 1).astype(float).where(sib.notna())
    h = num(raw.s03); d['bothparents'] = h.map({1: 1., 2: 0., 3: 0.})      # living without parents is missing in the authors' code
    e = pd.concat([valid(raw.s10A1), valid(raw.s10A2)], axis=1); d['parentsuni'] = (e == 3).any(axis=1).astype(float)
    d['risk'] = valid(raw.s24A1_1) - 1; d['patience'] = valid(raw.s25A1_1) - 1
    for n, q in ((3, 'FQ03'), (4, 'FQ04')):
        own, par = hours(pick(raw, q)), hours(pick(raw, q, '1')); t = {3: '', 4: '_nochild'}[n]; d['own' + t] = own; d['partner' + t] = par; d['gap' + t] = np.where(d.female == 1, par - own, own - par)
    q = lambda i: valid(num(raw[f'FQ02aA{i}']).where(raw.abcd == 1, num(raw[f'FQ02bA{i}']).where(raw.abcd == 2))).pipe(lambda v: v.where(v <= 100)); d['misper'] = np.where(d.female == 1, (91 - q(1)) / 10, (41 - q(2)) / 10)      # the authors set guesses of 0 and above 100 to missing
    x = x3 = 0
    for i in range(1, 5): v = valid(raw[f's30A{i}_1']).map({1: 5, 2: 4, 5: 3, 3: 2, 4: 1}); c = v[d.group == 'control']; x = x + (v - c.mean()) / c.std(); x3 = x if i == 3 else x3
    d['conform'] = (x - x.mean()) / x.std(); d['conform3'] = (x3 - x3.mean()) / x3.std(); d['seconds'] = num(raw.i_TIME); d['parentrec'] = (num(raw.F2) == 1) * 1.
    n = pd.read_stata(f'{SRC}/data/ifo Nachbefragung.dta', convert_categoricals=False); n = n[~n.i_TID.duplicated(keep=False)].set_index('i_TID'); d['back'] = d.id.isin(n.index) * 1.; d['own_later'] = hours(d.id.map(n.fq03di1p)); d['partner_later'] = hours(d.id.map(n.fq03di2p))
    for c in CON: d[c + '_i'] = d[c].fillna(d[c].mean()); d[c + '_m'] = d[c].isna() * 1.
    if everyone: return d
    d = d[d.weight.notna()].reset_index(drop=True); d['R'] = ((d.risk - d.risk.mean()) / d.risk.std()).fillna(0); d['T'] = ((d.patience - d.patience.mean()) / d.patience.std()).fillna(0); d['N'] = d.conform.fillna(0); return d
