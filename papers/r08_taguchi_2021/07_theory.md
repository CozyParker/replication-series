# Theory fit: r08_taguchi_2021
Status: written by Claude, 2026-12-28. Ratified by Varun Singoor, 2026-12-28 (decision card in the project thread). Two lines corrected after the audit, the log split and the reading of the rival, and one line on all rows added; approved by Varun Singoor, 2026-12-28. The plan (07_theory_plan.md) was fixed before any regression.

## Theory
Development banks replace local credit: support should matter more where local credit is thin.

## Result: not supported
| Test | Sample | Estimate (change in the support gap per 10 points of credit) | p | Prediction | Passed |
|---|---|---|---|---|---|
| T1, main | One row per project, 6,315 projects, 114 countries | +0.069 | 0.003 | negative | No, opposite sign |
| T2, country fixed effects | same | +0.024 | 0.49 | negative | No |
| T3, logs | same | +0.051 | 0.004 | negative | No, opposite sign |
| T5, without China | same | +0.015 | 0.67 | negative | No |

T4, the support gap in each half of credit, in dollars: 0.379 (p below 0.001) where credit is thin and 0.174 (p 0.64) where it is deep. This points the predicted way, but the deep half is too imprecise to compare. On logs, a split added after the plan, the halves are 0.698 and 0.779.

All rows, reported beside the main sample as planned: T1 +0.065 (p 0.008), T2 +0.021 (p 0.57).

By the rule fixed beforehand (neither T1 nor T2 passes), the theory is not supported.

## Reading
- The positive T1 comes from China: without it the estimate falls to 0.015.
- Within countries, the support gap does not change measurably as credit deepens.
- The rival, banks back larger projects everywhere, is not established either. Over all countries the gap rises with credit. Without China, or within countries, no clear change is found.

## Limits
Support is not random. Private credit measures all lending, not infrastructure lending. The test covers private-participation projects only.
