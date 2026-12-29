"""Builds every series from the raw files of the package (Zenodo 10652207). Set R16_SOURCE to the unzipped package and R16_CPI to the price file."""
import os, sys
import numpy as np
import pandas as pd
sys.dont_write_bytecode = True
SRC = os.environ['R16_SOURCE']
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '04_outputs')
A = pd.read_stata(os.path.join(SRC, 'data_raw', 'agg_raw_data.dta')).set_index('date')
A.index = A.index.to_period('M')


def inflation(p):
    """12-month change of the log price, and its standard deviation over the last 12 months (needs all 12, like the authors)."""
    y = 100 * np.log(p / p.shift(12))
    return y, y.rolling(12).std().where(y.shift(11).notna())


A['inf'], A['sd'] = inflation(A.cpiu)
A['ur'] = A.us_ur
A['f12'] = A.inf.shift(-12)
A['err_med'] = A.exp_infl_MI_med - A.f12
REC = [('1980-02', '1980-07'), ('1981-08', '1982-11'), ('1990-08', '1991-03'), ('2001-04', '2001-11'), ('2008-01', '2009-06'), ('2020-03', '2020-04')]
A['rec'] = False
for a, b in REC: A.loc[a:b, 'rec'] = True
US = A.loc['1982-03':]

NINE = ['PAGO', 'PEXP', 'BUS12', 'UNEMP', 'GOVT', 'DUR', 'CAR', 'HOM', 'INEXQ1']      # questions that are not about prices


def survey():
    """All answers from March 1982, one row per person."""
    use = ['CASEID', 'YYYYMM', 'WT', 'AGE', 'BIRTHY', 'SEX', 'INCOME', 'ECLGRD', 'PX1Q1', 'PX1Q2', 'PX1'] + NINE
    d = pd.read_csv(os.path.join(SRC, 'data_raw', 'Microdata_112421.csv'), skipinitialspace=True, usecols=use, low_memory=False)
    d = d.apply(pd.to_numeric, errors='coerce')
    d = d[d.YYYYMM >= 198203].copy()
    d['m'] = pd.PeriodIndex(d.YYYYMM.astype(int).astype(str), freq='M')
    d['px1q1'] = d.PX1Q1.where(d.PX1Q1 < 9)
    d['px1'] = d.PX1.where(d.PX1 != 99)
    d['up'] = d.px1q1 == 2                                              # "go up", after first saying "the same" (at the same rate)
    d['dk'] = np.where(d.up, 100.0 * (d.px1 == 96), np.nan)
    d['anydk'] = 100.0 * d.px1.isin([96, 98, -97])
    d['other_dk'] = 100 * np.mean([(d[c] == 8).astype(float) for c in NINE], axis=0)
    d['age'], d['birth'] = d.AGE, d.BIRTHY
    d['income'], d['wt'] = d.INCOME, d.WT
    d['female'] = np.where(d.SEX.notna(), (d.SEX == 2) * 1.0, 0.0)
    d['college'] = np.where(d.ECLGRD.isin([1, 5]), (d.ECLGRD == 1) * 1.0, np.nan)
    return d.merge(US[['inf', 'sd', 'ur', 'f12', 'rec']], left_on='m', right_index=True, how='left')


def wmedian(x, w):
    """Weighted median as in Stata: the first value past half the weight, or the mean of two if half (to 5 parts in a billion, set so that
    rounding of the weights gives the authors' value in every month; it matters in four months)."""
    k = np.isfinite(x) & (w > 0); x, w = x[k], w[k]
    if not len(x): return np.nan
    o = np.argsort(x, kind='stable'); x, c = x[o], np.cumsum(w[o].astype(np.float32).astype(float)); h = c[-1] / 2      # weights in single precision, as the authors' file stores them
    i = np.searchsorted(c, h * (1 - 5e-9))
    return (x[i] + x[i + 1]) / 2 if abs(c[i] - h) < 5e-9 * h and i + 1 < len(x) else x[i]


def beliefs(u):
    """The stated rate among the 'same rate' group, spread within each whole number as the authors do."""
    v = u.px1.where(~u.px1.isin([-97, 96, 98]))
    v = v.mask(v.between(50, 95), 50).mask(v.between(-96, -10), -10)
    u = u.assign(v=v).sort_values('CASEID', kind='stable')
    g = u.groupby(['m', 'v'], dropna=False)
    n, N = g.cumcount(), g.v.transform('size'); h = .49 + .01 * (u.v % 2 == 1)
    return np.where(N == 1, u.v, u.v - h + 2 * h * n / (N - 1).clip(lower=1)), u


def monthly(d, who=None):
    """Monthly series of the 'same rate' group: share that cannot name the rate, and the error of the stated rate."""
    x, u = beliefs(d[d.up]); u = u.assign(x=np.where(u.dk == 0, x, np.nan))      # spread first, then pick the group, like the authors
    if who is not None: u = u[who.loc[u.index]]
    g = u.groupby('m')
    s = pd.DataFrame({'dk': g.apply(lambda q: np.average(q.dk, weights=q.wt)), 'med': g.apply(lambda q: wmedian(q.x.values, q.wt.values)), 'n': g.size()})
    s = s.join(US[['inf', 'sd', 'ur', 'err_med', 'rec', 'infl_both_rescale']], how='right')
    s['err'] = s.med - s.inf; s['lag'] = s.med.shift(12) - s.inf
    return s


def prime(d):
    return d.birth.between(1919, 1957)
