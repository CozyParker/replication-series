# Theory plan: r12_heinze_2025

Drafted by Claude on 29 December 2026 and locked before any estimate was run. No person has checked it.

## Theory
A quota hands over the chair at once, but the say follows only with time. Villages, clerks and possible candidates have to see women govern before they treat a woman president as the president. So the gap in say should be smaller where the seat had already been reserved for women in the term before.
Sources: Beaman L, Chattopadhyay R, Duflo E, Pande R, Topalova P. Powerful Women: Does Exposure Reduce Bias? Quarterly Journal of Economics, 2009 (exposure to women leaders improves how they are rated in West Bengal). Mansbridge J. Should Blacks Represent Blacks and Women Represent Women? A Contingent "Yes". Journal of Politics, 1999.
The authors add earlier quotas as a control. They do not test whether the gap differs by them.
What would count against it: a gap as large, or larger, where the previous term was reserved too.

## Data
Quota now (reservation_women_admin); quota in the previous term (res_women_2010; the codebook says 2010); 98 and 76 councils without an earlier quota (now quota, now not), 49 and 97 with one. Outcome: the index of P9.

## Test
T1 (main): index on quota now, earlier quota, their product, and block effects; HC2 standard errors. Prediction: product above zero.
T2: randomisation test for the product: 10,000 re-draws of quota now inside block and earlier-quota cells, after removing the average gap (residuals under a constant effect); seed 12.
T3: the gap in each of the two groups.
T4: T1 for each of the eight measures, with Holm correction. Reported, not decisive.
T5: T1 with the number of terms ever reserved for women in place of earlier quota. The codebook does not say whether the current term is counted.
T6: T1 without one block at a time.

## Decision
- Supported: product above zero with p < 0.05 in T1 and in T2.
- Not supported: product at or below zero, or p >= 0.05, in T1.
- Mixed: T1 passes and T2 does not.
The smallest product that T1 could find with 80% power (2.8 x standard error) is reported beside the gap itself. T3 to T6 do not change the verdict.
