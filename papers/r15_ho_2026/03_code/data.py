"""Builds one row per woman from the authors' source files.
Set R15_SOURCE to <package>/data/source and R15_WORK to a private folder (holds the chosen controls written by 01_authors.R)."""
import os
import re
import numpy as np
import pandas as pd

SOURCE = os.environ.get('R15_SOURCE', 'data/source')
WORK = os.environ.get('R15_WORK', 'work')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '04_outputs')
ORDER = ['Flex', 'Time', 'Child', 'Timechild', 'Office']           # most to least flexible
FIXED = ['age', 'hindu', 'inlaws', 'child8', 'school']


def authors_number(name):
    """One record is cleared by hand in the authors' code. Its number is read from there, not repeated here."""
    f = os.path.join(SOURCE, '..', '..', 'code', 'build', 'setup-params.R')
    return int(re.search(name + r' *<- *(\d+)', open(f).read()).group(1))


def rd(name, **k):
    return pd.read_csv(os.path.join(SOURCE, name), **k)


def first_job(t):
    """Final round 1 arrangement: an upgraded woman counts as fully flexible."""
    if t == 'Control':
        return 'None'
    if t == 'Flex' or t.endswith('_Upgrade'):
        return 'Flex'
    return {'Time': 'Time', 'Child': 'Child', 'Timechild': 'Timechild', 'Loc': 'Office'}[t.split('_')[0]]


def second_job(t):
    return {'Flex': 'Flex', 'Time': 'Time', 'Child': 'Child', 'Timechild': 'Timechild', 'Loc': 'Office'}[t.split('_')[1]]


def women():
    d = rd('weojm_randomized.csv')
    d['r1'] = d.treatment.map(first_job)
    d['upgraded'] = d.treatment.str.endswith('_Upgrade')

    # round 1: who started
    t = rd('karya_tracking_all.csv', dtype=str).iloc[:, :5]
    t.columns = ['hid', 'call', 'accepted', 'later_refused', 'began']
    t = t[t.hid.notna()].copy()
    t['hid'] = t.hid.astype(float).astype(int)
    # the authors clear one record that was entered under the wrong number
    bad = t.hid == authors_number('hid_offer_miskeyed')
    t.loc[bad, ['accepted', 'later_refused', 'began']] = ['no', 'FALSE', 'FALSE']
    d = d.merge(t, on='hid', how='left')
    began = d.began.str.upper()
    acc = d.accepted.where(d.accepted.notna(), 'no').str.lower()
    d['start1'] = np.select([(began == 'FALSE') & (d.call == 'complete'), began == 'TRUE', acc == 'no'], [0, 1, 0], np.nan)
    d.loc[d.r1 == 'None', 'start1'] = 0

    # baseline
    b = pd.read_stata(os.path.join(SOURCE, 'weojm_ws1_survey.dta'), convert_categoricals=False)
    cols = [c for c in b.columns if c.startswith('ws1_hhros') or c in ('ws1_r3_age', 'ws1_a9_religion', 'ws1_a3a_educ_grade', 'ws1_a3_educ', 'ws1_a13_resp_empl_never')]
    d = d.merge(b[['hid'] + cols], on='hid', how='left')
    d['never'] = d.ws1_a13_resp_empl_never == 1

    # last survey and round 2
    e = rd('weojm_endline_survey.csv', usecols=['hid'])
    d['endline'] = d.hid.isin(e.hid)
    o = rd('round2_treatment_offers.csv')
    o = o[o.hid >= 1000].rename(columns={'round2_treatment': 'offer2'})
    d = d.merge(o, on='hid', how='left')
    for f, tag in (('round2_karya_tracking.csv', 'dig'), ('round2_nondig_tracking.csv', 'non')):
        x = rd(f, dtype=str)
        x.columns = ['hid', 'answer_' + tag, 'refused_' + tag, 'began_' + tag]
        x = x[x.hid.notna()].copy()
        x['hid'] = x.hid.astype(float).astype(int)
        assert x.hid.is_unique, f
        d = d.merge(x, on='hid', how='left')
    p = rd('portal_output_round2.csv', dtype=str)
    p = p[p.hid != 'Not Found'].copy()
    p['hid'] = p.hid.astype(float).astype(int)
    p['tasks2'] = p.completed.astype(float)
    d = d.merge(p[['hid', 'tasks2']], on='hid', how='left')
    return d


def second_round(d):
    """The women in the second lottery, with the outcome and the two groups."""
    g = d[d.endline & d.offer2.notna()].copy()
    g['r2'] = g.offer2.map(second_job)
    g['digital'] = g.offer2.str.startswith('Karya')
    no = (g.answer_dig.str.lower() == 'no') | (g.answer_non.str.lower() == 'no')
    yes = (g.answer_dig.str.lower() == 'yes') | (g.answer_non.str.lower() == 'yes')
    began = (g.began_dig.str.upper() == 'TRUE') | (g.began_non.str.upper() == 'TRUE')
    g['start2'] = np.where(no, 0, began).astype(float)
    g['accept2'] = np.where(no, 0, began | yes).astype(float)
    g['record2'] = g.answer_dig.notna() | g.answer_non.notna() | g.began_dig.notna() | g.began_non.notna()
    rows(g)
    return g


def rows(g, order=ORDER):
    """more: first job more flexible than the second. other: equally or less flexible. step: places between them."""
    pos = {k: i for i, k in enumerate(order)}
    a, b = g.r1.map(pos), g.r2.map(pos)
    treated = g.r1 != 'None'
    g['more'] = (treated & (a < b)).astype(float)
    g['other'] = (treated & (a >= b)).astype(float)
    g['step'] = np.where(g.more == 1, b - a, 0).astype(float)
    return g


def controls(name):
    return pd.read_csv(os.path.join(WORK, f'controls_{name}.csv')).set_index('hid')
