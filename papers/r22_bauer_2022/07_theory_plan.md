# Theory plan: r22_bauer_2022

Locked with the identification file, before any estimate.

Theory: fright is stronger than relief. When a meeting of the central bank makes the future of interest rates less certain, markets fall; when it makes that future clearer, they rise, but by less for a step of the same size.
Idea from Kahneman and Tversky, "Prospect Theory", Econometrica, 1979: a loss weighs more than a gain of the same size (text not read). The step to uncertainty after central bank meetings is ours. The working paper has no such test, as far as we have read it.

## Main test
The 197 meetings. S&P 500 return of the day (in percent) = a + b Surprise + r Rise + f Fall + error, where Rise is the uncertainty change if it is above zero, else zero, and Fall is the change if it is below zero, else zero. HC0 errors as in the paper. The theory says: r is below zero, and r is further from zero than f. Test: r - f.

## Verdict rule
- Supported: r - f is below zero with p under 0.05, and r is below zero.
- Contradicted: r - f is above zero with p under 0.05.
- Not supported: anything else. The write-up then gives the interval for r - f, to show what the test could have found.

## Second looks (cannot change the verdict)
| Id | Look |
|---|---|
| T1 | The same split for the VIX, the 10-year and 5-year yields and the dollar |
| T2 | Split at the average change at meetings (-0.016) and not at zero, because investors may expect some calm from every meeting |
| T3 | All other trading days, 1994 to 2020: same split, thousands of days |
| T4 | Without the five largest falls and the five largest rises |
| T5 | HC3 errors, and 9,999 random reorderings of the uncertainty change among meetings |

## Limits known before the test
37 rises only, and the largest is 0.052 while the largest fall is 0.137. A real difference of moderate size can be missed.
