# Theory test: r18_grewenig_2025

Drafted by Claude, 30 December 2026. The plan (07_theory_plan.md) was locked before any estimate.

**Theory:** breaking a norm is a risk, so people who dislike risk move towards it more (from Akerlof 1980; the step to risk is ours).
**Verdict by the locked rule: Mixed.** T1 is above zero with p below 0.05, T2 is not.

R is love of risk (0 to 10) in standard deviations. A number above zero means a smaller cut in hours.

| Id | Test | Result |
|---|---|---|
| T1 | Girls, treated x R (main) | +1.38 (0.65), p = 0.035. Smallest it could find: 1.82. |
| T2 | Girls and boys together | +0.60 (0.46), p = 0.20. Boys alone -0.62 (0.66), p = 0.35 |
| T3 | Girls below the median of risk; median or above | -3.60 (0.91); -1.82 (0.80). The difference is not clear (p = 0.13, added after the audit) |
| T4 | Girls, gap in the family | -0.73 (0.83), p = 0.38 |
| T5 | Patience in place of risk; both | -0.54 (0.70), p = 0.44; risk +1.57 (p = 0.012), patience -0.88 (p = 0.20) |
| T6 | Girls, hours without a child | +0.18 (0.54), p = 0.73 |
| T7 | Does the treatment change the answer on risk? | girls -0.17 (p = 0.18), all -0.11 (p = 0.27) |
| T8 | 2,000 new draws | T1: 3.7% as large (3.9% by t). T2: 24% (21%) |
| T9 | Girls, by treatment | salience +0.83 (p = 0.28), information +1.75 (p = 0.035), both +1.60 (p = 0.041) |
| T10 | With the wish to meet others' expectations | risk +1.28 (p = 0.049); the wish -1.32 (p = 0.037); correlation of the two -0.02 |

**Added later (05_added_later.py):**
- Girls minus boys in the link with risk: +1.88 (p = 0.044).
- Girls not found through their parents +0.49 (p = 0.53); found through them +2.12 (p = 0.082).
- With survey weights, girls: +1.57 (p = 0.020).
- Each of the other 11 characteristics in place of risk, girls: only schooling passes 5% (-1.02, p = 0.044).

**Reading.** Girls who dislike risk cut their hours more. It fits the theory, but it is one of 12 characteristics, would not pass a strict correction for 12 tests, and is not there for boys. The wish to meet others' expectations: our index in T10 uses four groups of people (family, friends, partner, society), as one of the two indexes in the authors' code. Without risk in the equation the link for girls is -1.40 (p = 0.026). With the other index, of three groups, it is -1.15 (p = 0.056). We added these two after the audit. The authors study this wish too, in a table that we did not read (O7). A survey made for this question would need more people.
