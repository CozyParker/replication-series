"""Table behind the chart on the website, taken from stress.csv. Usage: python -I 05_site_tables.py <outdir>"""
import sys, pandas as pd
o = sys.argv[1]; s = pd.read_csv(f'{o}/stress.csv').set_index('test')
keep = {'headline': 'Headline', 'Census 2011 farm, paper sample': 'Census, all workers', 'Census 2011 mfarm, paper sample': 'Census, main workers',
        'SE clustered by district': 'Clustered by district', 'without state 21 (n=2120)': 'Without Odisha', 'bandwidth 60': 'Within 60 people'}
t = s.loc[list(keep), ['b', 'se', 'p', 'n']].rename(index=keep, columns={'b': 'coef', 'n': 'N'})
t.insert(0, 'variable', 'road'); t.index.name = 'check'; t.to_csv(f'{o}/site_estimates.csv')
