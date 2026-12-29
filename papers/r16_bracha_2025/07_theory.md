# Theory fit: r16_bracha_2025

Written by Claude, 30 December 2026, from the plan locked before any estimate (07_theory_plan.md, LOCK.txt). No person has checked it.

## Theory
People learn from the inflation that they have lived through (Malmendier and Nagel 2016). In the same month, people with more inflation in their past should be able to name the rate more often.

## Result: supported by the rule in the plan, with a fragile base
Outcome: cannot name the rate (0 or 100). 27,801 people, a fixed effect for each month, controls for age, income, sex and college; errors clustered by month and year of birth. One more point of inflation lived through:

| Test | Estimate | Standard error | p | Prediction |
|---|---|---|---|---|
| T1 (main) | -2.43 | 0.59 | 0.0001 | below zero |
| T2: a fixed effect for each year of age | -2.64 | 0.59 | <0.0001 | below zero |
| T3: power 1 and power 3 | -2.22, -2.20 | 0.46, 0.69 | <0.0001, 0.002 | |
| T4: average since age 18, people of 25 or more | -0.98 | 0.27 | 0.0005 | |
| T5: inflation below 2.5% / higher | -3.14 / -1.08 | 0.96 / 0.68 | 0.002 / 0.11 | |
| T6: all people, any "don't know" on prices | -1.69 | 0.21 | <0.0001 | |
| T7: other "don't know" answers as a control | -2.11 | 0.56 | 0.0003 | |
| T7: other "don't know" answers as the outcome | -0.40 | 0.12 | 0.0009 | zero |
| T8: ages 25 to 75 | -2.42 | 0.63 | 0.0002 | |

T9: one standard deviation within a month is 0.40 points of inflation, or -0.96 points in the share (standard error 0.23). Smallest change that T1 could reliably find: 1.64.

## Looks added later that make it weaker
- False price histories, added by the audit: the 12-month rates since 1914 were moved along by 3, 5, 7 and more years, and inflation lived through was built again. For T1, 19% of 54 false histories give a t-value as large as the real one, and 11% one as far below zero. For T2 (27 histories): 15% and 11%. So the p-values above overstate the certainty. The histories are few and overlap; this is a rough guide.
- T5: the difference between the two groups of months is -2.05 (standard error 1.02, p = 0.047), a borderline case.
- Year of birth squared and cubed added to T2: -0.73 (standard error 0.75, p = 0.33).
- T1 for 1982 to 1999: -0.62 (0.77, p = 0.42). For 2000 to 2021: -12.12 (2.50), too large to take literally.
- T7: the share of other "don't know" answers moves too, though it should not.

## A look that says nothing for the theory
Without month effects, present inflation falls from -1.30 to -0.10 once inflation lived through is added. 90% of the variation of inflation lived through lies between months, and its monthly average has a correlation of -0.98 with time. That average alone gives -0.08. So this repeats the finding on slow change.

## Reading and limits
Within a month, inflation lived through depends on age only. T2 takes out every fixed difference between ages, and with the month effects also any straight trend over years of birth. A curved difference between generations stays in, and the first look above shows that it could carry the result. The result is fragile. So the test speaks for the theory and does not settle it. The verdict follows the rule in the plan.
The rival view (people who lived through high inflation find low rates not worth attention, 2019 version of the paper) predicts the opposite sign. It does not fit.
