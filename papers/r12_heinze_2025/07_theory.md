# Theory fit: r12_heinze_2025

Written by Claude, 29 December 2026, from the plan locked before any estimate (07_theory_plan.md, LOCK.txt). No person has checked it.

## Theory
A quota hands over the chair at once, but the say follows only with time. So the gap in say should be smaller where the seat was reserved for women in the previous term too.

## Result: not supported
320 councils, block effects, HC2 (heteroskedasticity-consistent, type 2) standard errors. Outcome: index of the eight measures, in standard deviations of the non-quota councils.

| Test | Estimate | Standard error | p | Prediction |
|---|---|---|---|---|
| T1 (main): quota now x quota in the previous term | -0.061 | 0.127 | 0.63 | above zero |
| T2: the same, 10,000 re-draws | | | 0.61 | |
| T3: gap, previous term not reserved | -0.445 | 0.081 | <0.001 | |
| T3: gap, previous term reserved | -0.506 | 0.096 | <0.001 | smaller than the row above |
| T5: quota now x terms ever reserved | -0.042 | 0.059 | 0.48 | above zero |

T4: none of the eight measures shows a difference (every Holm p = 1.0; every plain p above 0.38). T6: without one block at a time, T1 runs from -0.141 to 0.015 and is never significant.

## Reading and limits
The test could reliably find only a difference of 0.356, against a gap of 0.445. The 95% interval of T1 (-0.311 to 0.189) leaves room for one earlier term to close up to about 42% of the gap (added later). The number of terms is reported by the council. It almost certainly counts the current one: 94 of the 98 councils with a quota now and none before report at least one. The product in T5 is the same either way. Without block effects T1 is -0.250 (p = 0.08), further from the prediction (added after the audit). The codebook calls the previous term "2010". The result speaks against a quick catch-up after one term. It does not contradict Beaman and others (2009), who measured how voters rate leaders, in another state.
