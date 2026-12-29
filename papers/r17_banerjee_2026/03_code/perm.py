"""New draws of the lot: each station gets the whole treatment path of another station in the same district, highway group and pilot group."""
from data import *


class Lot:
    def __init__(self, y='accidents_dark'):
        m = monthly(); self.m = m[m.deaths_dark.notna()].copy(); d = daily(); d['month'] = d.date.dt.to_period('M'); d = d[d.date <= '2011-12-31']
        st = m.groupby('ps').agg(distcode=('distcode', 'first'), thanacode=('thanacode', 'first'), highway=('highway', 'first'), past=('past', 'first')); st['pilot'] = d[d.date < '2011-02-01'].groupby(K).pilot2_treatment.first().reindex(pd.MultiIndex.from_frame(st[K])).notna().values
        self.st = st; self.n = len(st); ix = pd.Series(st.index, pd.MultiIndex.from_frame(st[K])); d['ps'] = ix.reindex(pd.MultiIndex.from_frame(d[K])).values; d = d[d.ps.notna()].copy(); d['ps'] = d.ps.astype(int)
        self.months = sorted(self.m.month.unique()); mi = {v: i for i, v in enumerate(self.months)}; days = sorted(d.date.unique()); di = {v: i for i, v in enumerate(days)}; T = len(days); at = (d.ps.values, d.date.map(di).values)
        k = (d.thanacode == 63) & (d.month == '2011-12'); assert y in COUNTS
        def full(v, fill=0.): a = np.full((self.n, T), fill); a[at] = v; return a
        self.y = full(d[y].fillna(0).values); self.have = full(1.); self.dur = full(d.during.values).astype(int); self.aft = full(d.after.values); self.dm = np.array([mi[pd.Timestamp(t).to_period('M')] for t in days])
        self.path = {c: full(q.astype(float).values) for c, q in (('fixed', d.tc_strategy == 1), ('rot', d.tc_strategy == 2), ('team', d.lines == 1))}
        l = self.m[self.m.month >= '2012-01']; self.L = len(self.months); f = lambda c: l.pivot(index='ps', columns='month', values=c).reindex(index=range(self.n), columns=self.months)
        self.ly, self.lw = f(y).values, f('days').values; self.lon = f('on').fillna(0).values; self.late = {c: f(c).fillna(0).values for c in ('fixed', 'rot', 'team')}
        self.Z = np.log(st.past.values); self.Z = (self.Z - self.Z.mean()) / self.Z.std(ddof=1); self.block = pd.factorize(pd.MultiIndex.from_arrays([st.distcode, st.highway, st.pilot]))[0]
        assert not np.isnan(self.ly[:, -1]).all()

    def rows(self, s):
        """s[i]: the station whose treatment path station i gets."""
        n, L = self.n, self.L; dur, on = self.dur[s], self.dur[s] + self.aft[s]; key = (np.arange(n)[:, None] * L + self.dm[None, :]) * 2 + dur; key = key.ravel(); h = self.have.ravel(); N = n * L * 2
        b = lambda v: np.bincount(key, (v * self.have).ravel(), N); w = np.bincount(key, h, N); g = w > 0; W = w[g]; ps, mo = np.nonzero(g)[0] // 2 // L, np.nonzero(g)[0] // 2 % L
        Y = b(self.y)[g] / W; V = {c: b(on * p[s])[g] / W for c, p in self.path.items()}
        i, j = np.nonzero(~np.isnan(self.ly)); ps = np.r_[ps, i]; mo = np.r_[mo, j]; W = np.r_[W, self.lw[i, j]]; Y = np.r_[Y, self.ly[i, j]]
        for c in V: V[c] = np.r_[V[c], (self.lon * self.late[c])[s][i, j]]
        return ps, mo, W, Y, V

    def fit(self, s, theory=False, together=False):
        ps, mo, w, y, V = self.rows(s); z = self.Z[ps]; X = [V['fixed'] + V['rot'], V['team']] if together else [V['fixed'], V['rot'], V['team']]
        if theory: X = [X[0] * z] + X if together else [X[0] * z, X[1] * z] + X
        D = np.zeros((len(y), self.n + self.L - 1)); D[np.arange(len(y)), ps] = 1; k = mo > 0; D[np.nonzero(k)[0], self.n + mo[k] - 1] = 1
        if theory: M = np.zeros((len(y), self.L - 1)); M[np.nonzero(k)[0], mo[k] - 1] = z[k]; D = np.c_[D, M]
        A = np.c_[np.column_stack(X), D]; Aw = A * w[:, None]; B = np.linalg.pinv(Aw.T @ A, hermitian=True); b = B @ (Aw.T @ y); e = y - A @ b; p = len(X); H = Aw * e[:, None] @ B[:, :p]
        S = np.column_stack([np.bincount(ps, H[:, i], self.n) for i in range(p)]); se = np.sqrt((S ** 2).sum(0) * self.n / (self.n - 1)); return b[:p], b[:p] / se

    def draw(self, rng):
        s = np.arange(self.n)
        for g in np.unique(self.block): i = np.nonzero(self.block == g)[0]; s[i] = rng.permutation(i)
        return s
