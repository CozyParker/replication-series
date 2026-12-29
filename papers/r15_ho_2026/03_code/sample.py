"""The round 2 frame and the headline regression, shared by the checks and the theory test."""
import numpy as np
import pandas as pd
from data import *
from est import fit, contrast, holm, demean

GRADES = {0: 0, 1: 1, 3: 14, 4: 16, 5: 17, 6: 18, 7: 14}   # years of school by level, from the authors


def background(x):
    x['age'] = x.ws1_r3_age
    x['hindu'] = (x.ws1_a9_religion == 1).astype(float)
    x['inlaws'] = x.ws1_hhros_inlaws
    x['child8'] = x.ws1_hhros_child_u8
    s = x.ws1_a3a_educ_grade.where(~x.ws1_a3_educ.isin(GRADES), x.ws1_a3_educ.map(GRADES))
    x['school'] = s.fillna(s.median())




d = women()
background(d)
g = second_round(d)


def r2fe(x):
    return pd.DataFrame({'r2_' + k: (x.r2 == k).astype(float) for k in ORDER[1:] if (x.r2 == k).any()}, index=x.index)


def reg(x, cols=('more', 'other'), extra=None, y='start2', hc3=False):
    parts = [x[list(cols)], r2fe(x)] + ([] if extra is None else [extra])
    return fit(x[y], pd.concat(parts, axis=1), x.strata_control, hc3)


def chosen(x, name):
    return controls(name).loc[x.hid].set_index(x.index)


never, worked = g[g.never], g[~g.never]
