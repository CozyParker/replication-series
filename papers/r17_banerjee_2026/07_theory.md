# Theory fit: r17_banerjee_2026

Written by Claude, 30 December 2026, from the plan locked before any estimate (07_theory_plan.md, LOCK.txt). No person has checked it.

## Theory
Harm is concentrated in few places, so police effort pays most there (after Weisburd 2015, on crime). Rotating checkpoints should prevent more night accidents where many accidents happened before.

## Result: supported by the rule in the plan
Outcome: night accidents for each station and day. 4,724 rows, 183 stations. Z is the log of accidents in 2008 to 2010, in standard deviations. The year 2010 holds the pilot and some months of the outcome. Z has its own month effects. Errors clustered by station.

| Test | Rotating x Z | Standard error | p | Fixed x Z | p |
|---|---|---|---|---|---|
| T1 (main) | -0.0090 | 0.0030 | 0.003 | -0.0069 | 0.035 |
| T2: all checkpoints together | -0.0081 | 0.0027 | 0.003 | | |
| T4: percent (Poisson, log points) | -0.062 | 0.079 | 0.44 | -0.160 | 0.062 |
| T5: highway in place of Z | -0.0026 | 0.0077 | 0.73 | -0.0138 | 0.14 |
| T5: Z, with highway beside it | -0.0091 | 0.0028 | 0.002 | -0.0067 | 0.038 |
| T6: accidents by day | -0.0022 | 0.0056 | 0.70 | -0.0059 | 0.25 |
| T6: deaths at night | -0.0062 | 0.0029 | 0.036 | -0.0028 | 0.30 |

T3, change with rotating checkpoints by third of past accidents: -0.0001 (p = 0.97), -0.0148 (p = 0.010), -0.0202 (p = 0.006); top minus bottom -0.0201 (p = 0.014). Fixed: +0.0047, -0.0035, -0.0099, none clear.
T7, without one station: -0.0107 to -0.0082, p 0.001 to 0.005.
T8, 2,000 new draws of the lot: 0.45% as large for T1 and 0.25% for T2 (by t-value 0.45% and 0.3%).
Smallest coefficient that T1 could reliably find: 0.0084.

## What limits it
T4 stands beside the verdict, as planned. In percent the effect of rotating checkpoints does not clearly grow with Z. So more accidents are avoided in busy stations mainly because more happen there. The result speaks for sending few police to such places. It does not show that drivers there react more.

## Looks added later
- False start in April 2011: rotating x Z -0.0021 (p = 0.65), fixed x Z +0.0008 (p = 0.87).
- Percent by third (Poisson), rotating: +8% (interval -39% to +91%), -39% (-58% to -10%), -28% (-44% to -9%). Fixed: +46%, -8%, -17%, none clear.
- All checkpoints together, percent: -0.115 log points for each step of Z (p = 0.087). This leans towards the theory, but is not clear.
- After the audit, Z from 2008 and 2009 only: rotating x Z -0.0096 (0.0031, p = 0.003), fixed x Z -0.0073 (p = 0.030), all checkpoints -0.0085 (p = 0.003); percent -0.076 log points for rotating (p = 0.36) and -0.165 for fixed (p = 0.057).

## Reading and limits
The rival view (drivers avoid checkpoints, and busy areas have more roads around them) predicts an equal or smaller effect in busy stations. In numbers it does not fit. In percent the data cannot tell the two apart. Past accidents were not given by lot, so something else that goes with them may matter. The theory is about crime in small places such as streets. We use it for accidents in whole police-station areas, which is our step and not Weisburd's.
