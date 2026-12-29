"""Builds the station-months from the raw daily and monthly files (own code, after the authors' cleaning scripts)."""
import os, numpy as np, pandas as pd
SRC = os.path.join(os.environ['R17_SOURCE'], '2_data'); OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '04_outputs')
K = ['distcode', 'thanacode']; read = lambda f, c=None: pd.read_stata(os.path.join(SRC, f), convert_categoricals=False, columns=c)
AFTER = 90; PILOT_END = pd.Timestamp('2011-01-31'); SPILL = [f'pool_{g}in_{k}' for g in ('', 'fix_', 'surp_') for k in (10, 20, 40)]
COUNTS = [f'{a}{b}' for a in ('accidents', 'deaths', 'serious', 'injuries') for b in ('', '_day', '_dark')]
HOURS = [f'{a}{h}' for a in ('accidents', 'deaths') for h in list(range(24)) + [99]]


def daily(after=AFTER):
    s = read('rawdata/survey_schedule_daywise_anon.dta', K + ['date', 'treatment', 'tc_strategy', 'lines', 'frequency', 'accidents2008', 'accidents2009', 'accidents2010', 'highway', 'urban', 'roadblock', 'extra_staff'])
    a = read('admindata/accidents_daily_anon.dta')[K + ['date'] + COUNTS + HOURS]; a = a[(a.date >= '2010-08-01') & (a.date <= '2011-12-31')]
    st = a[K].drop_duplicates(); grid = st.merge(pd.DataFrame({'date': pd.date_range('2010-08-01', '2011-12-31')}), how='cross'); a = grid.merge(a, on=K + ['date'], how='left')
    a[COUNTS + HOURS] = a[COUNTS + HOURS].fillna(0)
    p = read('rawdata/pilot2_alldata_anon.dta', K + ['date', 'pilot2_treatment', 'pilot2_strategy', 'pilot2_lines', 'pilot2_frequency', 'roadblock'])
    x = s.merge(a, on=K + ['date'], how='outer').merge(p, on=K + ['date'], how='outer', suffixes=('', '_p')); x['roadblock'] = x.roadblock.fillna(x.roadblock_p)
    x = x.merge(read('rawdata/SpilloverDistances_anon.dta', K + ['date'] + SPILL), on=K + ['date'], how='outer').sort_values(K + ['date']).reset_index(drop=True); g = x.groupby(K)
    for c in ['treatment', 'tc_strategy', 'lines', 'frequency', 'accidents2008', 'accidents2009', 'accidents2010', 'highway', 'urban'] + [c for c in x if c.startswith('pilot2_')]: x[c] = g[c].transform('mean')
    drop = x.pilot2_treatment.notna() & x.tc_strategy.isna() & x.distcode.isin([5, 8]); early = x.date <= PILOT_END
    x['main_strategy'] = x.tc_strategy; x['main_treatment'] = x.treatment
    for c, q in (('treatment', 'pilot2_treatment'), ('lines', 'pilot2_lines'), ('tc_strategy', 'pilot2_strategy'), ('frequency', 'pilot2_frequency')): x.loc[early & x[q].notna(), c] = x[q]
    x = x[~drop & x.treatment.notna()].copy(); early = x.date <= PILOT_END
    x['past'] = x[['accidents2008', 'accidents2009', 'accidents2010']].sum(axis=1); x['past'] = x.groupby(K).past.transform('max')
    x['during'] = 0.; x['after'] = 0.; x['days_after'] = 0.
    rb = (x.roadblock == 1) & x.extra_staff.isna()
    for part in (~early, early):
        q = x[rb & part].groupby(K).date.agg(['min', 'max']); f = pd.MultiIndex.from_frame(x[K]); lo, hi = pd.Series(q['min'].reindex(f).values, x.index), pd.Series(q['max'].reindex(f).values, x.index)
        x.loc[(x.date >= lo) & (x.date <= hi), 'during'] = 1; n = (x.date - hi).dt.days; k = (n > 0) & (n <= after); x.loc[k, 'after'] = 1; x.loc[k, 'days_after'] = n[k]
    x['pilot_treated'] = (x.pilot2_treatment == 1).astype(float); x['assigned'] = (x.roadblock == 1).astype(float); return x


def monthly(after=AFTER, keep_unsplit=False, extra=()):
    d = daily(after); d['month'] = d.date.dt.to_period('M'); G = K + ['month', 'during']; one = ['lines', 'frequency', 'treatment', 'tc_strategy', 'highway', 'urban', 'past', 'pilot_treated']
    m = d.assign(days=1.).groupby(G + one, dropna=False).agg({**{c: 'sum' for c in COUNTS + ['days', 'assigned'] + list(extra)}, 'after': 'mean', 'days_after': 'max', 'date': 'mean', **{c: 'mean' for c in SPILL}}).reset_index(); m['src'] = 0
    p = pd.concat([read('admindata/accidents_post_anon.dta'), read('admindata/accidents_mar-oct_anon.dta')])[K + ['month', 'accidents', 'deaths', 'serious', 'accidents_dark', 'deaths_dark']]; p['month'] = p.month.dt.to_period('M'); p['src'] = 1
    p = p[p.month != '2011-12']; p['days'] = 31.; p.loc[p.month.astype(str).isin(['2012-04', '2012-06', '2012-09']), 'days'] = 30.
    k = (m.thanacode == 63) & (m.month == '2011-12'); m.loc[k, ['accidents', 'serious', 'deaths']] = 1     # the authors correct this station by hand
    m = pd.concat([m, p]).sort_values(K + ['month', 'date'], kind='stable').reset_index(drop=True); late = m.month >= '2012-01'
    for c in one: m[c] = m[c].where(~late | m[c].notna(), m.groupby(K)[c].ffill())
    m = m[m.treatment.notna()].reset_index(drop=True); m.loc[m.month.astype(str).isin(['2012-01', '2012-02']), 'deaths_dark'] = np.nan
    for o in ('accidents', 'deaths'): m[o + '_day'] = m[o + '_day'].fillna(m[o] - m[o + '_dark'])
    for mo, n in (('2012-01', 31), ('2012-02', 28), ('2012-03', 31), ('2012-04', 30)):     # the days after the end run on into 2012
        pre = m.days_after.shift(1); i = m.index[(m.month == mo) & (pre != 0) & (pre < after) & (m.thanacode == m.thanacode.shift(1))]
        m.loc[i, 'days_after'] = pre[i] + np.minimum(after - pre[i], 31 if mo == '2012-04' else n); m.loc[i, 'after'] = (m.days_after[i] - pre[i]) / (31 if mo == '2012-04' else n)
    m['during'] = m.during.fillna(0); m['after'] = m.after.fillna(0); m['days_after'] = m.days_after.fillna(0); m['on'] = m.during + m.after; m[SPILL] = m[SPILL].fillna(0)
    for c in COUNTS + list(extra): m[c] = m[c] / m.days
    m['ps'] = m.groupby(K).ngroup(); m['fixed'] = (m.tc_strategy == 1) * 1.; m['rot'] = (m.tc_strategy == 2) * 1.; m['team'] = (m.lines == 1) * 1.
    for c in ('fixed', 'rot', 'team'): m[c + '_on'] = m[c] * m.on; m[c + '_during'] = m[c] * m.during; m[c + '_after'] = m[c] * m.after
    for f in (1, 2, 3): m[f'rot{f}_on'] = m.rot_on * (m.frequency == f); m[f'fixed{f}_on'] = m.fixed_on * (m.frequency == f)
    return m
