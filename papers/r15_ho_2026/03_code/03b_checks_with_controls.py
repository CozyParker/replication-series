"""The planned checks again with the chosen controls (column 4). The plan asks for them; the first run left them out and the audit found it.
Controls: always the ones the authors' lasso chose for all women who had never worked, also in smaller samples. usage: python3 03b_checks_with_controls.py"""
from sample import *
L = []
def one(i, what, r, n, c='more'): L.append(dict(id=i, what=what, b=r.b[c], se=r.se[c], p=r.p[c], n=n))
C = chosen(never, 'never')
def go(i, what, x, **k): one(i, what, reg(x, extra=C.loc[x.index], **k), len(x))
y = never.assign(anyjob=(never.r1 != 'None').astype(float)); one('P6', 'any first offer', reg(y, ['anyjob'], extra=C), len(y), 'anyjob')
for k in ORDER[1:]:
    x = never[never.r2 == k]; one('P7', f'second job {k} only', fit(x.start2, pd.concat([x[['more', 'other']], C.loc[x.index]], axis=1), x.strata_control), len(x))
for k in ORDER: go('P7', f'without second job {k}', never[never.r2 != k])
S = []
for k in sorted(never.strata_control.unique()):
    x = never[never.strata_control != k]; S.append(reg(x, extra=C.loc[x.index]).loc['more'])
S = pd.DataFrame(S); lo, hi = S.sort_values('b').iloc[0], S.sort_values('b').iloc[-1]
for nme, r in (('lowest', lo), ('highest', hi)): L.append(dict(id='P8', what=f'without one stratum, {nme}', b=r.b, se=r.se, p=r.p, n=np.nan))
L.append(dict(id='P8', what='without one stratum, highest p', b=np.nan, se=np.nan, p=S.p.max(), n=len(S)))
go('P10', 'accepted the offer', never, y='accept2')
dig = never[never.digital].copy(); go('P10', 'digital second jobs, started', dig)
for c in (10, 50, 100):
    dig[f't{c}'] = (dig.tasks2.fillna(0) >= c).astype(float); go('P10', f'digital second jobs, at least {c} tasks', dig, y=f't{c}')
go('P11', 'chance of having a record', never.assign(rec=never.record2.astype(float)), y='rec'); go('P11', 'only women with a record', never[never.record2])
for nme, o in (('fixed hours and no children swapped', ['Flex', 'Child', 'Time', 'Timechild', 'Office']), ('no children and both limits swapped', ['Flex', 'Time', 'Timechild', 'Child', 'Office'])):
    go('P12', nme, rows(never.copy(), o))
go('P12', 'office left out', never[(never.r1 != 'Office') & (never.r2 != 'Office')])
go('P13', 'without upgraded women', never[~never.upgraded])
go('P14', 'other second jobs', never[~never.digital])
I = pd.DataFrame({f'{a}>{b}': ((never.r1 == a) & (never.r2 == b)).astype(float) for a in ORDER for b in ORDER}, index=never.index)
r = fit(never.start2, pd.concat([I, r2fe(never), C], axis=1), never.strata_control)
up = [f'{a}>{b}' for i, a in enumerate(ORDER) for b in ORDER[i + 1:]]; rest = [c for c in I if c not in up]
for nme, Q in (('ten step-down pairs', up), ('fifteen others', rest)):
    for w, how in ((pd.Series(1 / len(Q), Q), 'equally'), (I[Q].sum() / I[Q].sum().sum(), 'by women')):
        b, se, p = contrast(r, w.to_dict()); L.append(dict(id='P18', what=f'{nme}, weighted {how}', b=b, se=se, p=p, n=int(I[Q].sum().sum())))
L = pd.DataFrame(L); L.to_csv(os.path.join(OUT, 'checks_with_controls.csv'), index=False)
pd.set_option('display.width', 200, 'display.max_colwidth', 90); print(L.round(4).to_string())
