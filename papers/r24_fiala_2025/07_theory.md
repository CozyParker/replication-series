# Theory test: r24_fiala_2025

Drafted by Claude, 30 December 2026. The plan (07_theory_plan.md) was locked before any estimate.

**Theory:** fear closes a road more than length does. A way to travel helps most those girls who were bothered on the way to school before (idea from Borker 2021, abstract only; the step to bicycles is ours).
**Verdict by the locked rule: Not supported.** The product is above zero and not clear. The theory needs it below zero and clear.

"Product" says by how much the effect of the bicycle differs for girls who had been teased, whistled at or called names on the way in 2017. Unless named, the outcome is days missed in a week. 95% intervals in brackets.

| Id | Look | Estimate | p | Girls |
|---|---|---|---|---|
| main | product: bicycle x teased before | +0.12 (-0.14 to +0.39) | p = 0.36 | 1,950 |
| T1 | effect: never teased before | -0.33 (-0.51 to -0.14) | p < 0.001 | 1,271 |
| T1 | effect: teased before | -0.20 (-0.46 to +0.05) | p = 0.11 | 679 |
| T1 | teased before, no bicycle: more days missed | +0.02 (-0.16 to +0.19) | p = 0.86 | 1,950 |
| T1 | three steps, effect: never | -0.33 (-0.51 to -0.14) | p < 0.001 | 1,271 |
| T1 | three steps, effect: not often | -0.17 (-0.44 to +0.11) | p = 0.23 | 471 |
| T1 | three steps, effect: often or all the time | -0.29 (-0.75 to +0.17) | p = 0.21 | 208 |
| T2 | teased, with length in hours | +0.12 (-0.15 to +0.38) | p = 0.38 | 1,950 |
| T2 | length in hours, with teased | +0.05 (-0.13 to +0.23) | p = 0.57 | 1,950 |
| T2 | teased, with thirds of the way | +0.12 (-0.15 to +0.39) | p = 0.40 | 1,950 |
| T2 | middle third, with teased | -0.28 (-0.56 to +0.00) | p = 0.054 | 1,950 |
| T2 | top third, with teased | +0.11 (-0.26 to +0.47) | p = 0.57 | 1,950 |
| T2 | length in hours, alone | +0.06 (-0.12 to +0.23) | p = 0.54 | 1,950 |
| T3 | teased, with age, grade and wealth | +0.12 (-0.16 to +0.39) | p = 0.40 | 1,950 |
| T4 | share of other girls in the school teased, from 0 to 1 [shares from 0.042 to 0.840] | -0.28 (-1.36 to +0.80) | p = 0.61 | 1,952 |
| T5 | days late, product [never teased -1.3351, teased -1.6518] | -0.32 (-0.57 to -0.06) | p = 0.014 | 1,950 |
| T5 | missed school for safety, product [never teased -0.0698, teased -0.0595] | +0.01 (-0.07 to +0.09) | p = 0.79 | 1,951 |
| T5 | teased after, product [never teased -0.0784, teased -0.0647] | +0.01 (-0.07 to +0.10) | p = 0.75 | 1,952 |
| T5 | left school, product [never teased -0.0350, teased 0.0086] | +0.04 (+0.00 to +0.09) | p = 0.043 | 2,445 |
| T5 | days missed, school records 2019, first count, product [never teased -3.8315, teased -3.6313] | +0.20 (-0.92 to +1.32) | p = 0.72 | 1,643 |
| T5 | the same, second count [never teased -3.6236, teased -2.9783] | +0.65 (-0.62 to +1.91) | p = 0.31 | 1,641 |
| T6 | ratio of ratios (Poisson), log [ratio 1.2049 (0.8796 to 1.6504); never teased 0.6681, teased 0.8050] | +0.19 (-0.13 to +0.50) | p = 0.24 | 1,950 |
| T7 | 9,999 reorderings of the schools inside districts | +0.13 | p = 0.35 | 1,950 |
| T7 | jackknife by school [each school left out: 0.0720 to 0.1584] | +0.12 (-0.14 to +0.39) | p = 0.36 | 1,950 |
| T8 | has an answer on missed days, product [never teased 0.0661, teased 0.0014] | -0.06 (-0.14 to +0.01) | p = 0.085 | 2,132 |
| T9 | without days missed before | +0.10 (-0.17 to +0.36) | p = 0.46 | 1,950 |

Before the bicycles teased girls missed 0.31 days more than the others (interval 0.20 to 0.42, 2,456 girls, no weights).

With 80% power the main test could find a difference of 0.38 days, more than the whole effect of the bicycle. A smaller difference can be missed.

**Reading.** Teased girls missed more school before. A year later that gap is small among girls without a bicycle (0.07, p = 0.45, added later). The bicycle does not cut their missed days more than those of other girls. The estimate leans the other way in the girls' answers and in the school records, and is not clear in any of them. T5 has two results under 5% that point in opposite directions: teased girls gain more punctuality, and they gain less in staying at school. Six outcomes were looked at, and with the Holm correction neither stays under 5%. Girls who left school have no answer on missed days, and T8 shows that among teased girls the bicycle did not raise the share who have one.
