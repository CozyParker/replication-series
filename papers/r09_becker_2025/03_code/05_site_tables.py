"""Tables behind the charts on the website, taken from the result tables. Not new estimates."""
import pandas as pd
from data import OUT
m = pd.read_csv(OUT / 'match.csv'); c = pd.read_csv(OUT / 'checks.csv').set_index('check'); a = pd.read_csv(OUT / 'after_the_lock.csv').set_index('spec')
l = pd.read_csv(OUT / 'leave_one_country_out.csv'); r = [('Headline', m.iloc[0]), ('Without South Africa', l.set_index('left_out').loc['South Africa']),
    ('Without both', a.loc['without South Africa and Kazakhstan']), ('Countries equal', c.loc['P10']), ('India only', c.loc['P12'])]
pd.DataFrame([dict(check=k, variable='herding', coef=v['coef'], se=v['se'], p=v['p'], N=int(v['n'])) for k, v in r]).to_csv(OUT / 'site_estimates.csv', index=False, float_format='%.6g')
l.sort_values('n').rename(columns={'left_out': 'country_left_out'})[['country_left_out', 'coef', 'se', 'p', 'n']].to_csv(OUT / 'site_leave_one_out.csv', index=False, float_format='%.6g')
