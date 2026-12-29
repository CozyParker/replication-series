"""P1: Tables 1 to 4 of the 2020 working paper (as read through a web tool)."""
from data import *
from est import *
d = build(); L = []
def add(tab, sub, what, printed, ours, k): L.append(dict(table=tab, sample=sub, what=what, printed=printed, ours=ours, digits=k, match='Exact' if abs(round(ours, k) - printed) < 10 ** -k / 2 else 'Differs'))
G = {'girls': d[d.female == 1], 'boys': d[d.female == 0], 'all': d}
T1 = {'girls': [(-2.610, .600, 23.84, 1164, .099), (2.240, .766, 7.65, 1164, .075)], 'boys': [(-1.814, .650, 31.13, 836, .039), (-1.415, .980, 10.88, 836, .050)], 'all': [(-2.187, .445, 27.06, 2000, .191), (.708, .608, 9.07, 2000, .044)]}
T2 = {'girls': [((-1.965, .731), (-2.582, .774), (-3.250, .718), .101), ((2.207, .924), (1.969, .970), (2.552, .941), .076)], 'boys': [((-1.328, .823), (-1.578, .872), (-2.418, .786), .041), ((-1.233, 1.283), (-2.145, 1.295), (-.951, 1.200), .051)], 'all': [((-1.534, .555), (-2.132, .581), (-2.827, .534), .193), ((.779, .756), (.372, .785), (.963, .748), .045)]}
for s, q in G.items():
    for j, y in enumerate(('own', 'gap')):
        r = reg(q, y, ['treat'] + CX); p = T1[s][j]
        for w, v, o, k in (('b', p[0], r.b.treat, 3), ('se', p[1], r.se.treat, 3), ('control mean', p[2], q[q.treat == 0][y].mean(), 2), ('people', p[3], r.attrs['n'], 0), ('R2', p[4], r.attrs['r2'], 3)): add('1', s, f'{y}: {w}', v, o, k)
        r = reg(q, y, ['salience', 'information', 'both'] + CX); p = T2[s][j]
        for t, (b, e) in zip(('salience', 'information', 'both'), p): add('2', s, f'{y}: {t} b', b, r.b[t], 3); add('2', s, f'{y}: {t} se', e, r.se[t], 3)
        add('2', s, f'{y}: R2', p[3], r.attrs['r2'], 3)
T3 = {'all': (-1.673, .493, .553, .518, .447, .359, -1.120, 26.15, 1319, .199), 'girls': (-1.673, .676, .641, .691, .503, .465, -1.032, 22.63, 734, .109), 'boys': (-1.537, .702, .438, .788, .378, .564, -1.098, 30.48, 585, .028)}
b = d[d.back == 1]; f = pd.concat([b.assign(later=0., h=b.own), b.assign(later=1., h=b.own_later)]); f['info_later'] = f['info'] * f.later
for s, p in T3.items():
    q = f if s == 'all' else f[f.female == (s == 'girls')]; r = reg(q, 'h', ['info', 'info_later', 'later'] + CX, cl='id')
    for (w, o, k), v in zip([(f'{t} {z}', r[z][t], 3) for t in ('info', 'info_later', 'later') for z in ('b', 'se')] + [('info in the follow-up', combo(r, {'info': 1, 'info_later': 1})[0], 3), ('control mean', q[(q['info'] == 0) & (q.later == 0)].h.mean(), 2), ('people', q.id.nunique(), 0), ('R2', r.attrs['r2'], 3)], p): add('3', s, w, v, o, k)
T4 = {'all': (-1.334, .687, -.046, .266, .292, .219, 965, .197), 'girls': (-1.017, 1.241, -.145, .403, .366, .302, 565, .116), 'boys': (-1.297, .845, -.020, .400, .215, .303, 400, .045)}
d['mis_both'] = d.misper * d.both
for s, p in T4.items():
    q = d if s == 'all' else d[d.female == (s == 'girls')]; r = reg(q[q.group.isin(['salience', 'both'])], 'own', ['both', 'mis_both', 'misper'] + CX)
    for (w, o, k), v in zip([(f'{t} {z}', r[z][t], 3) for t in ('both', 'mis_both', 'misper') for z in ('b', 'se')] + [('people', r.attrs['n'], 0), ('R2', r.attrs['r2'], 3)], p): add('4', s, w, v, o, k)
L = pd.DataFrame(L); L.to_csv(os.path.join(OUT, 'match.csv'), index=False); print(len(L), (L.match == 'Exact').sum()); print(L[L.match != 'Exact'].round(4).to_string()); print(L[(L.table == '1') & (L['sample'] == 'girls')].round(4).to_string())
