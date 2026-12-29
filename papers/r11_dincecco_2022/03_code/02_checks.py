"""P3 to P15 of 01_identification.md."""
import numpy as np, pandas as pd
from multiprocessing import Pool
from scipy.optimize import minimize_scalar
from data import *; from est import fit, wild, design
H = [X, POP] + GEO; d0 = load(); d = d0.dropna(subset=[Y] + H).copy(); SO = '_250_1757'

def row(id, label, s, y=Y, x=H, k=X, fe=ST, cl=ST):
    r, c = fit(s, y, x, fe), fit(s, y, x, fe, cl)
    return dict(id=id, check=label, var=k, b=r.b[k], se_robust=r.se[k], p_robust=r.p[k], se_state=c.se[k], p_state=c.p[k], lo=c.lo[k], hi=c.hi[k], n=r.attrs['n'], clusters=c.attrs['G'])
def one(s):
    r, c = fit(d[d[ST] != s], Y, H), fit(d[d[ST] != s], Y, H, ST, ST)
    return dict(left_out=s, districts=int((d[ST] == s).sum()), b=r.b[X], p_robust=r.p[X], p_state=c.p[X], lo=c.lo[X], hi=c.hi[X])

if __name__ == '__main__':
    o = [row('P3', 'Headline, clustered by state', d)]
    d['light1'], d['ihs'] = np.log1p(d.lights), np.arcsinh(d.lights)
    for y, l in (('light1', 'ln(1 + light)'), ('ihs', 'Inverse hyperbolic sine of light'), ('lights', 'Light itself')): o.append(row('P6', l, d, y))
    o.append(row('P7', 'No population density', d, x=[X] + GEO))
    o.append(row('P7', 'Population density in 1000 in its place', d, x=[X, 'lnhyde1000'] + GEO))
    L = ['Land_250_1758_1839', 'Land_250_1840_1946']; x = [X] + L + H[1:]
    for k in [X] + L: o.append(row('P8', 'With later battles', d, x=x, k=k))
    o.append(row('P9', 'Only exposure above zero', d[d[X] > 0]))
    o.append(row('P10', 'Without the ten brightest districts', d.drop(d.lights.nlargest(10).index)))
    o.append(row('P11', 'Without districts with light below 0.1', d[d.lights >= .1]))
    o.append(row('P12', 'Grid-square effects, clustered by square', d, fe='squareid', cl='squareid'))
    for km in (100, 500): o.append(row('P13', f'Exposure within {km} km', d, x=[f'Land_{km}_1757'] + H[1:], k=f'Land_{km}_1757'))
    o.append(row('P14', 'Without the north-west', d[~d[ST].isin(['Punjab', 'Haryana', 'Himachal Pradesh', 'Chandigarh', 'NCT of Delhi'])]))
    for k in (X, 'Siege' + SO): o.append(row('P15', 'With exposure to sieges', d, x=[X, 'Siege' + SO] + H[1:], k=k))
    o = pd.DataFrame(o); o.round(5).to_csv(OUT / 'checks.csv', index=False); print(o.round(3).to_string())
    print('P3 wild cluster bootstrap p:', w := wild(d, Y, H, X))
    with Pool(4) as p: q = pd.DataFrame(p.map(one, sorted(d[ST].unique())))
    q.round(5).to_csv(OUT / 'one_state_out.csv', index=False)
    print('P4 range', q.b.min(), q.loc[q.b.idxmin(), 'left_out'], q.b.max(), q.loc[q.b.idxmax(), 'left_out'], '| not significant, robust:', list(q[q.p_robust >= .05].left_out), 'state:', q[q.p_state >= .05][['left_out', 'b', 'p_state']].values.tolist())
    # P5 fake maps
    la, lo = np.radians(d.latitude_gadm), np.radians(d.longitude_gadm); la, lo = la.to_numpy(), lo.to_numpy()
    h = np.sin((la[:, None] - la) / 2) ** 2 + np.cos(la[:, None]) * np.cos(la) * np.sin((lo[:, None] - lo) / 2) ** 2; D = 12742 * np.arcsin(np.sqrt(np.clip(h, 0, 1)))
    z = ((d[X] - d[X].mean()) / d[X].std(ddof=0)).to_numpy(); iu = np.triu_indices(len(z), 1); dd, zz = D[iu], np.outer(z, z)[iu]
    bins = np.arange(0, 1001, 50); mid = (bins[1:] + bins[:-1]) / 2; cor = np.array([zz[(dd >= a) & (dd < a + 50)].mean() for a in bins[:-1]])
    rg = minimize_scalar(lambda r: ((cor - np.exp(-mid / r)) ** 2).sum(), bounds=(5, 2000), method='bounded').x
    C = np.linalg.cholesky(np.exp(-D / rg) + 1e-8 * np.eye(len(z))); F = C @ np.random.default_rng(11).standard_normal((len(z), 2000))
    A = design(d, H[1:], ST); Q = np.linalg.qr(A)[0]; e0 = d[Y].to_numpy() ; e0 = e0 - Q @ (Q.T @ e0); n, k = len(z), A.shape[1] + 1
    def t(M): M = M - Q @ (Q.T @ M); s = (M ** 2).sum(0); b = e0 @ M / s; E = e0[:, None] - M * b; return b / np.sqrt((M ** 2 * E ** 2).sum(0) / s ** 2 * n / (n - k))
    t0, tf = t(z[:, None])[0], t(F); fake = dict(range_km=rg, t_real=t0, share_as_large=np.mean(abs(tf) >= abs(t0)), share_above_1_96=np.mean(abs(tf) >= 1.96), t95=np.quantile(abs(tf), .95), wild_p=w, maps=2000)
    pd.Series(fake).round(5).to_csv(OUT / 'fake_maps.csv', header=['value'], index_label='item'); pd.DataFrame(dict(km=mid, correlation=cor)).round(4).to_csv(OUT / 'fake_maps_fit.csv', index=False)
    np.savetxt(OUT / 'fake_maps_t.csv', tf.round(4), header='t', comments='', fmt='%.4f'); print('P5', fake)
