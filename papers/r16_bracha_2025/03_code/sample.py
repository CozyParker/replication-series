"""Frames shared by the scripts."""
from data import *
from est import ols, newey, dkraay, cluster, cosine, table, lagsum

C = ['inf', 'sd', 'ur']
WHO = ['age', 'income', 'female', 'college']
d = survey()
s = monthly(d).loc['1982-03':'2021-11']
u = d[d.up].copy()
for c in WHO: u[c + '_z'] = (u[c] - u[c].mean()) / u[c].std()
Z = C + [c + '_z' for c in WHO]


def stage1(q):
    """The authors' model of the error in the stated rate, and the log size of what it leaves (their second measure)."""
    X = pd.DataFrame({'lag': q.lag, **{c + '_lag': q[c] * q.lag for c in C}, **{c: q[c] for c in C}})
    r, m = newey(q.err, X); a = np.log(m['e'].abs()).reindex(q.index); r2, m2 = newey(a, q[C]); return r, r2, a


def euro():
    """Euro area: the aggregate and the country panel."""
    x = pd.read_excel(os.path.join(SRC, 'data_raw', 'eu_consumer_survey_q5_9_21_2021.xlsx'), sheet_name='TOT')
    x.index = pd.to_datetime(x['TOT']).dt.to_period('M'); keep = [c for c in x if c.startswith('CONS.') and c.endswith('.TOT.5.N.M')]
    x = x[keep].apply(pd.to_numeric, errors='coerce'); x.columns = [c.split('.')[1].lower() for c in keep]
    w = pd.read_excel(os.path.join(SRC, 'data_raw', 'eu_consumer_survey_weights_9_21_2021.xlsx')); w = w.rename(columns={w.columns[0]: 'A'}); w = w[pd.to_datetime(w.A, errors='coerce').notna()]
    w.index = pd.to_datetime(w.A).dt.year; w = w.drop(columns='A'); w.columns = [c.lower() for c in w.columns]
    def one(k):
        i, sd = inflation(A['hicp' + k]); return pd.DataFrame({'dk': x[k], 'inf': i, 'sd': sd, 'ur': A['ur' + k]}).reindex(x.index)[lambda q: q.index.year >= 1997]
    P = []
    for k in 'de fr it es at be cy ee fi el ie lv lt lu mt nl pt sk si'.split():
        q = one(k); q['k'] = k; q['w'] = q.index.year.map(w[k].astype(float).to_dict()); q['wt'] = A['wt' + k].reindex(q.index); P.append(q)
    P = pd.concat(P); P['m'] = P.index
    return one('ea').dropna(subset=['dk']), P.reset_index(drop=True)
