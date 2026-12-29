"""Reads the authors' two files. Set R12_RAW to the package's data folder. Written by Claude (AI); original code."""
import os, pathlib, numpy as np, pandas as pd
RAW = pathlib.Path(os.environ['R12_RAW']); OUT = pathlib.Path(__file__).resolve().parents[1] / '04_outputs'; OUT.mkdir(exist_ok=True)
Q, PREV, ID = 'reservation_women_admin', 'res_women_2010', 'r_villageid'
NAMES = {'sarpanch_nominate_BDO': 'Nominated to speak to BDO', 'sarpanch_most_influence_gp': 'Perceived most influential',
 'gs_sarpanch_works_independently': 'Perceived works independently', 'self_perception_most_influence': 'Self-perception most influential',
 'most_influential_gd': 'Most influential in discussion', 'prop_speakingtime_sarpanch': 'Proportion spoken discussion',
 'sarpanch_spoke_villageneeds': 'Responded to village prompt', 'sarpanch_spoke_first_responsibilities': 'Responded first to responsibilities'}
Y = list(NAMES); HEAD = Y[1]
def load():
    g = pd.read_csv(RAW / 'group-sarpanch-gramsevak_survey.csv'); n = pd.read_csv(RAW / 'notable_survey.csv')
    g = g.merge(n.groupby(ID)[Y[:2]].mean().reset_index(), on=ID, how='left')      # notables averaged by council
    g['district'] = g[ID] // 1000; g['block'] = g[ID] // 100                      # our reading of the village number
    c = g[g[Q] == 0]
    g['index'] = pd.concat([(g[y] - c[y].mean()) / c[y].std() for y in Y], axis=1).mean(axis=1)
    n['block'] = n[ID] // 100
    return g, n
