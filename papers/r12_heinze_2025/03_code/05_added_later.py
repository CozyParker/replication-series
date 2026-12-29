"""Looks added after the results. Named in the write-up and in NOTES.md."""
from data import *; from est import *
g, n = load(); t = pd.read_csv(OUT / 'theory.csv'); a = t[t.what == 'quota now x earlier quota'].iloc[0]; b = t[t.what == 'quota now, no earlier quota'].iloc[0]
R = [dict(id='A1', what='largest shrinkage inside the 95% interval of T1, as a share of the gap without earlier quota', value=a.hi / -b.b)]
v = [y for y in Y if y != 'prop_speakingtime_sarpanch']; s = g.dropna(subset=v)
R.append(dict(id='A2', what='all seven yes/no measures in favour of the president (notable averages at least one half): quota', value=(s[v] >= .5).all(axis=1)[s[Q] == 1].mean()))
R.append(dict(id='A2', what='the same: no quota', value=(s[v] >= .5).all(axis=1)[s[Q] == 0].mean()))
c = pd.read_csv(OUT / 'checks.csv'); z = c[~c.id.isin(['P13', 'P15'])]; R.append(dict(id='A3', what='largest p over P1 to P11 and P14', value=z.p.max())); R.append(dict(id='A3', what='number of these estimates', value=len(z)))
pd.DataFrame(R).to_csv(OUT / 'added_later.csv', index=False); print(pd.DataFrame(R).to_string())
g['group'] = np.where(g[Q] == 1, 'quota women', np.where(g.sarpanch_female == 1, 'non-quota women', 'non-quota men'))
b = g.groupby('group')[['sarpanch_age', 'sarpanch_education', 'sarpanch_political_experience', 'sarpanch_entered_GP_building', 'sarpanch_gram_sabha_pre_election']].mean(); b['councils'] = g.group.value_counts()
b.to_csv(OUT / 'background_by_group.csv'); print(b.round(3).to_string())
# after the first audit: A5 the count of women's terms without the current one; A6 background with block effects; A7 the theory test without block effects
g['past_terms'] = g.number_terms_reservations_women - g[Q]; T = ['overall_percent_open_gp', 'pilgrimage_sites']; R = []
def add(i, y, r, k=Q): R.append(dict(id=i, measure=NAMES.get(y, y), **{c: r.loc[k, c] for c in ('b', 'se', 'lo', 'hi', 'p', 'n')}))
for y in Y + ['index']: add('A5', y, ols(g, y, [Q, 'past_terms'] + T))
F = ['sarpanch_age', 'sarpanch_education', 'sarpanch_political_experience', 'sarpanch_entered_GP_building', 'sarpanch_gram_sabha_pre_election']; s = g.dropna(subset=F)
for y in (HEAD, 'index'): add('A6 raw', y, ols(s, y, [Q], 'block')); add('A6 equal background', y, ols(s, y, [Q] + F, 'block'))
g['prod'] = g[Q] * g[PREV]
for y in (HEAD, 'index'): add('A7', y, ols(g, y, ['prod', Q, PREV]), 'prod')
pd.DataFrame(R).to_csv(OUT / 'added_after_audit.csv', index=False); print(pd.DataFrame(R).round(4).to_string())
print('councils where the count is at least current plus previous:', int((g.number_terms_reservations_women >= g[Q] + g[PREV]).sum()))
