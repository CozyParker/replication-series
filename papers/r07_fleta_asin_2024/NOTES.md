# Notes
## Result (2026-12-27)
Headline: 0.3593, standard error 0.1520, t 2.36, 2,215 projects. Paper: 0.359, t 2.36. Grade: Exact.
All 22 models with a risk coefficient match the paper (ratio 0.978 to 1.001). R and Python agree to eight decimals.

## Deviations from the paper
- Renewable share: later World Bank release (mean 31.715 against 32.262). Moves Models 13 to 23 slightly.
- Standard errors: the design treated coefficients and variances separately. A joint version, added after the headline run, reproduces the paper's t-statistics and Wald statistics (Model 3: 2819.21). The grade is Exact with either.

## Found in the paper
- The result depends on Brazil. Without Brazil: 0.067, p = 0.08. Leaving out any other country keeps p below 0.05.
- Within Brazil it depends on 130 BROT rows. Without them: 0.015, p = 0.79. 128 of the 130 are nine utilities repeated year after year; most also distribute electricity.
- BOO, one step riskier than BOT, attracts less investment than BOT, not more (-0.36, p = 0.06). The effect is not a steady rise along the scale.
- Large and small hydro labels are swapped in Tables 2 and 3 only. Table 4 has them right.
- The World Bank support variable equals "any bank listed" (1,157). Projects naming a World Bank Group lender: 190; coefficient 0.18 instead of 0.34.
- Table 4 prints a likelihood-ratio statistic of 146.96 for Model 3; the rebuilt value is 149.96. The other Table 4 models match, so this looks like a misprint.
- Capacity mixes units: 124 projects are not recorded in megawatts. Without them: 0.288, p = 0.11.

## Status of the checks
Checks 1 to 7 in 08_robustness.py were planned before the run (PRD and 01_identification.md), except "Only BOT and BOO" in check 3, which was not listed. Check 8 is exploratory: it was added after check 2 showed the Brazil result.

## Discrepancy diagnosis
None needed for the headline.

## Grade
Exact, confirmed by Varun on 2026-12-27.

## Theory test (S5T)
Run on 2026-12-27 from `07_theory_plan.md`. Not supported; see `07_theory.md`. One row per project gives 1,930 projects, not 2,007, because credit data is missing for 83 of the 2,215 rows.
