"""Load the authors' files and build the household-week panel."""
import os
from pathlib import Path
import numpy as np, pandas as pd
RAW = Path(os.environ['R14_RAW'])                    # folder "input" of the package
OUT = Path(__file__).resolve().parent.parent / '04_outputs'
FOODS = ['exp_freq', 'exp_tempt', 'exp_nfreq', 'exp_inv', 'exp_tot', 'exp_food', 'exp_perishable', 'exp_nonperishable']
rd = lambda f: pd.read_stata(RAW / f, convert_categoricals=False)


def load():
    s, w, a, o = rd('survey_data.dta'), rd('survey_data_weekly.dta'), rd('administrative_data_full.dta'), rd('administrative_data_full_hh.dta')
    k = ['hhn_long', 'interview_date']
    a = a.merge(o[k + ['balance', 'deposit_week', 'withdrawal_week']], on=k, how='left', suffixes=('', '_o'))
    for v in ('balance', 'deposit_week', 'withdrawal_week'): a[v] = a[v] + a[v + '_o'].fillna(0)
    d = w.merge(a[k + ['week', 'balance', 'deposit_week', 'withdrawal_week']], on=k, how='left', validate='1:1')
    d = d.merge(s.drop(columns=['village']), on='hhn_long', how='left', validate='m:1')
    assert len(d) == 2685 and d.week.notna().all()
    d = d.rename(columns={'hhn_long': 'hh', 'account_new': 'T'}).astype(float)
    d['w'] = np.arcsinh(d.wage); d['inc'] = np.arcsinh(d.income)
    d = d.sort_values(['hh', 'week', 'interview_date']).reset_index(drop=True)
    return d, s.rename(columns={'hhn_long': 'hh', 'account_new': 'T'})
