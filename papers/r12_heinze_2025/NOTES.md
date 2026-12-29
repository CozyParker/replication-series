# Notes: r12_heinze_2025 (cycle 7)

- The authors' R code and all their knitted tables were read before the lock (D-010).
- The paper itself was read through a web tool that summarises pages. Our network refuses the author's site.
- The authors' cluster_ate() divides the variances by the number of councils twice in the degrees of freedom. The effect is in the fourth decimal of the interval (P2).
- "Block" is our reading of the village number: first digit = district (115, 105 and 100 councils), first two digits = block (19). The codebook does not say so.
- Three of the 38 cells of block and earlier quota hold only one kind of council and do not move in P5 and T2.
- The index uses the measures a council has; five councils lack one measure and one lacks another.
- P7 uses three traits that differ at 10% in Table D.1. Traits known only for part of the councils (the police patil's caste) were left out, as planned.
- P12, quota women against non-quota men, equals the authors' Table H.1 to the third decimal.

- number_terms_reservations_women almost certainly counts the current term (found by the audit). P7 as planned therefore holds equal a part of the quota itself. The version without the current term is A5 in added_after_audit.csv. The locked plan calls it "number of earlier women's terms"; it is left as it is.
- Not read: the authors' online Appendix A, B and J. The package holds tables C.1 to I.8.

## Compared with the authors' own appendix
P6 = Tables I.1 to I.8, model 3: all eight agree at two decimals. P12, first pair = Table H.1. P13 is related to Tables G.2 to G.9 and G.13, which use other methods. The audit also matched Tables D.1 (8 rows), G.1 and G.13.

## Published statement that we do not reproduce
The note to Table F.1 says that all but one measure pass Benjamini-Hochberg at 5%. The largest of the eight p-values is 0.022, below 0.05, so all eight pass.

## Added after the results (03_code/05_added_later.py)
A1 the largest catch-up inside the interval of T1; A2 share of councils where all seven yes/no measures favour the president (6% against 20%); A3 the largest p over the planned checks and their number.
A4 (04_outputs/background_by_group.csv) the background of the three groups.

After the first audit (04_outputs/added_after_audit.csv): A5 the count of terms without the current one; A6 equal background with block effects; A7 the theory test without block effects. The interval of 31% to 73% for the share that remains comes from the audit (audit_extra.py).

## Deviations from the locked plan
None.

## Grade
Exact, by the rule in PROTOCOL section 4 (-0.1049 against -0.105). Given by Claude, not confirmed by a person.
