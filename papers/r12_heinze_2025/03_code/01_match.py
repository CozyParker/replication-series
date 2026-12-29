from data import *; from est import *
g, n = load()
PUB = [(.565,.669,-.104,-.160,-.047,.000),(.628,.732,-.105,-.167,-.043,.001),(.619,.890,-.271,-.363,-.179,.000),(.757,.860,-.103,-.191,-.015,.022),
       (.129,.318,-.189,-.277,-.100,.000),(.228,.329,-.101,-.135,-.066,.000),(.605,.844,-.238,-.335,-.142,.000),(.701,.844,-.143,-.236,-.051,.002)]
rows = []
for i, y in enumerate(Y):
    r = gap(g[y], g[Q], i < 2); p = dict(zip(['quota','other','b','lo','hi','p'], PUB[i]))
    rows.append(dict(measure=NAMES[y], **{f'pub_{k}': v for k, v in p.items()}, **r, same=all(abs(round(r[k], 3) - v) < 1.5e-3 for k, v in p.items()), same3=all(abs(round(r[k], 3) - v) < 1e-9 for k, v in p.items())))
t = pd.DataFrame(rows); t.to_csv(OUT / 'match.csv', index=False); print(t.round(4).to_string())
