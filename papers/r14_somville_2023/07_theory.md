# Theory fit: r14_somville_2023

Written by Claude, 29 December 2026, from the plan locked before any estimate (07_theory_plan.md, LOCK.txt). No person has checked it.

## Theory
A buffer has to be filled before it can help (Deaton 1991). The tie between wage and food should loosen step by step as savings build up.

## Result: not supported
2,685 household weeks, 201 households, household and week effects, errors by household. Outcome: food, inverse hyperbolic sine.

| Test | Estimate | Standard error | p | Prediction |
|---|---|---|---|---|
| T1 (main): wage x offered x week, per ten weeks | 0.015 | 0.017 | 0.37 | below zero |
| T2: the same, 10,000 re-draws (3,995 as large) | | | 0.40 | |
| T3: difference in weeks 1 to 6 | -0.070 | 0.031 | 0.027 | near zero |
| T3: weeks 7 to 13 | -0.085 | 0.046 | 0.064 | |
| T3: weeks 21 to 24 | -0.026 | 0.021 | 0.23 | largest |
| T5: T1 for total spending | 0.018 | 0.021 | 0.39 | below zero |
| T5: T1 for calories | 0.042 | 0.042 | 0.32 | below zero |
| T6: difference in good weeks | 0.045 | 0.035 | 0.20 | helps first here |
| T6: difference in bad weeks | -0.088 | 0.027 | 0.001 | |

T4: among the offered households interviewed in a week, the average balance rises from 65 rupees (week 1) to 273 (week 24), and the share with money in the account from 16% to 62%. The median is zero until week 9 and 25 to 50 rupees after. T7: without one village at a time, T1 runs from 0.006 to 0.022 and is never significant.

## Reading and limits
The smallest change that T1 could reliably find is 0.047 per ten weeks, against a headline of 0.052. So the test is weak. The verdict follows the rule in the plan. The wage seems to include the interview payment (see 06_writeup.md), which touches every row above. With the payment taken out, T1 is -0.001 (standard error 0.010, p = 0.93), and the smallest change it could find is 0.028 (added after the audit, 04_outputs/added_after_audit.csv). The verdict stays.
