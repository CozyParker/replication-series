# Theory test: r22_bauer_2022

Drafted by Claude, 30 December 2026. The plan (07_theory_plan.md) was locked before any estimate.

**Theory:** fright is stronger than relief. A meeting that makes the future of interest rates less certain moves markets more than a meeting that makes it clearer by the same amount (idea from Kahneman and Tversky 1979, text not read; the step to central bank meetings is ours).
**Verdict by the locked rule: Not supported.** For shares the difference is above zero and not clear. The theory needs it below zero and clear.

"Rise" and "fall" are the change in the price for one percentage point of uncertainty, for days when uncertainty rises and for days when it falls. "Difference" is rise minus fall. For shares, the theory expects it below zero; for the VIX, the yields and the dollar, above zero. 95% intervals in brackets. At meetings the policy surprise is held equal.

| Id | Outcome | Rise | Fall | Difference | Days |
|---|---|---|---|---|---|
| main | S&P 500, meetings | -7.41 (p = 0.50) | -8.83 (p = 0.13) | +1.42 (-25.20 to +28.04), p = 0.92 | 197 |
| T1 | VIX, meetings | +23.55 (p = 0.19) | +21.85 (p = 0.16) | +1.71 (-53.01 to +56.43), p = 0.95 | 197 |
| T1 | 10-year yield, meetings | +1.75 (p = 0.006) | +0.53 (p = 0.055) | +1.22 (-0.16 to +2.59), p = 0.084 | 197 |
| T1 | 5-year yield, meetings | +1.64 (p = 0.003) | +0.45 (p = 0.066) | +1.19 (-0.00 to +2.38), p = 0.050 | 197 |
| T1 | dollar index, meetings | +9.50 (p = 0.082) | +2.82 (p = 0.22) | +6.68 (-6.13 to +19.49), p = 0.30 | 195 |
| T2 | S&P 500, split at the average change | -4.53 (p = 0.51) | -10.68 (p = 0.15) | +6.15 (-16.57 to +28.88), p = 0.59 | 197 |
| T2 | VIX, split at the average change | +15.64 (p = 0.14) | +25.20 (p = 0.23) | -9.56 (-65.08 to +45.96), p = 0.73 | 197 |
| T2 | 10-year yield, split at the average change | +1.08 (p = 0.006) | +0.49 (p = 0.18) | +0.59 (-0.57 to +1.75), p = 0.32 | 197 |
| T2 | 5-year yield, split at the average change | +1.02 (p = 0.005) | +0.40 (p = 0.22) | +0.62 (-0.43 to +1.66), p = 0.24 | 197 |
| T2 | dollar index, split at the average change | +6.45 (p = 0.044) | +2.29 (p = 0.45) | +4.16 (-5.93 to +14.26), p = 0.42 | 195 |
| T3 | S&P 500, ordinary days, no surprise in the data | -6.22 (p < 0.001) | -4.16 (p = 0.008) | -2.06 (-6.82 to +2.71), p = 0.40 | 6,505 |
| T3 | VIX, ordinary days, no surprise in the data | +9.87 (p < 0.001) | +11.51 (p < 0.001) | -1.63 (-8.38 to +5.11), p = 0.64 | 6,501 |
| T3 | 10-year yield, ordinary days, no surprise in the data | +0.72 (p < 0.001) | +0.79 (p < 0.001) | -0.08 (-0.42 to +0.26), p = 0.65 | 6,513 |
| T3 | 5-year yield, ordinary days, no surprise in the data | +0.77 (p < 0.001) | +0.85 (p < 0.001) | -0.08 (-0.44 to +0.27), p = 0.65 | 6,513 |
| T3 | dollar index, ordinary days, no surprise in the data | +1.78 (p = 0.001) | +2.28 (p < 0.001) | -0.50 (-2.41 to +1.41), p = 0.61 | 6,344 |
| T3 added later | S&P 500, ordinary days, 2-year yield held equal | -10.23 (p < 0.001) | -8.43 (p < 0.001) | -1.79 (-6.59 to +3.00), p = 0.46 | 6,504 |
| T3 added later | VIX, ordinary days, 2-year yield held equal | +15.07 (p < 0.001) | +17.06 (p < 0.001) | -1.99 (-8.86 to +4.88), p = 0.57 | 6,500 |
| T3 added later | 10-year yield, ordinary days, 2-year yield held equal | +0.21 (p = 0.010) | +0.24 (p < 0.001) | -0.04 (-0.27 to +0.19), p = 0.74 | 6,512 |
| T3 added later | 5-year yield, ordinary days, 2-year yield held equal | +0.16 (p < 0.001) | +0.19 (p < 0.001) | -0.03 (-0.16 to +0.10), p = 0.62 | 6,512 |
| T3 added later | dollar index, ordinary days, 2-year yield held equal | +1.56 (p = 0.005) | +2.01 (p = 0.003) | -0.46 (-2.35 to +1.44), p = 0.64 | 6,344 |
| T4 | S&P 500, without five largest falls and rises | +5.75 (p = 0.73) | -4.83 (p = 0.31) | +10.58 (-25.69 to +46.86), p = 0.57 | 187 |
| T5 | S&P 500, HC3 | -7.41 (p = 0.56) | -8.83 (p = 0.19) | +1.42 (-29.85 to +32.70), p = 0.93 | 197 |
| T5 | S&P 500, 9,999 reorderings |  |  | p = 0.92 |  |

The package has no policy surprise for ordinary days. So T3 was run without it, and once more with the day's change of the 2-year yield held equal (added later).
The smallest difference that the main test could find with 80% power is 38 percent per percentage point. On ordinary days it is 7. The whole effect is about 9, so only the test on ordinary days could have found a difference of the size of the effect.

**Reading.** Shares and the VIX show no sign of the idea, at meetings or on ordinary days. For yields at meetings the rise counts about three times as much as the fall, close to clear (p = 0.08 and 0.05), but there are only 37 rises, it is weaker if the split is at the average change (p = 0.32 and 0.24), and ordinary days show nothing like it. So we see no general rule that fright beats relief.
