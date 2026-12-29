# Identification: r16_bracha_2025

Drafted by Claude on 30 December 2026 and locked before any estimate was run. No person has checked it (D-051). Seen before the lock: two working papers through a web tool, the authors' code, their result tables, counts of answer codes for single questions over the whole period, and the spread of age and year of birth. No regression was run, and no share of "don't know" answers was put beside inflation, age or year of birth.

## Question
Do people pay more attention to inflation when it is higher?

## Design
Monthly survey of consumers in the United States, March 1982 to November 2021 (477 months). People who say that prices will go up "at the same rate" as now are asked again and then for the rate. The share among them who cannot give one is the measure of inattention. It is compared with inflation over the past 12 months.

## Estimand and equation (from the authors' code)
share "don't know" in month t, percent = b x inflation over 12 months + c x standard deviation of that rate over the last 12 months + d x unemployment rate + constant + error. Least squares, Newey-West standard errors with 12 lags. Answers weighted by the survey weights. Headline: b.

## Assumptions
1. Not giving a rate means not knowing the present rate.
2. The people who say "the same rate" are a stable group: who enters it does not change with inflation in a way linked to knowing.
3. Nothing else that moves over the 40 years explains both: how the survey is done, education, a general habit of saying "don't know".
4. Twelve lags are enough for the standard errors.

## Threats
- Both series move slowly. Two slow series can look related by chance, and standard errors with 12 lags can be too small.
- Inflation fell in the 1980s and jumped in 2021. A few years may carry the result.
- People may say "don't know" more often to every question in some years.
- The authors do not claim a cause, and neither do we.

## Target and grade
Headline: -0.958, standard error 0.265, 477 months, Table 2 column 1. Judged at three decimals. Grades as in PROTOCOL section 4.

## Method
Everything is written again in Python from the raw survey file and the raw series in the package. We do not have Stata.

## Planned checks (each must appear in the write-up)
Significance is judged at 5%, two-sided. "Headline" means b in column 1.

| Id | Check |
|---|---|
| P1 | Every coefficient, standard error, count and adjusted R-squared in Tables 1, 2, 3, C.1 and C.2 |
| P2 | Our monthly shares, from the raw file, against the authors' monthly series |
| P3 | Standard errors: Newey-West with 24, 36 and 60 lags; and a cautious small-sample version (equal-weighted cosine, 8 terms) |
| P4 | Circular shifts: inflation and the two controls moved along the 477 months by every possible number of months from 12 to 465, wrapped around; share of shifts with a t-value (12 lags) at least as large |
| P5 | With a straight time trend; and with a quadratic one |
| P6 | Changes over 12 months in place of levels, all variables, 12 lags |
| P7 | Without one calendar year at a time; without 2021; without 2008 and 2009 |
| P8 | Halves: before and from 2002; and before 1993, 1993 to 2007, from 2008 |
| P9 | General "don't know" habit: the share of "don't know" to nine other questions (own finances past and next year, business next year, unemployment, government policy, buying household goods, a car, a house, own income) among the same people. As the outcome in the same equation, and as an extra control in the headline |
| P10 | All people asked: the share of all who say "don't know" at any step of the question on prices; and the share of all who enter the "same rate" group, as outcomes |
| P11 | Without survey weights; months weighted by the number of answers; months with fewer than 30 answers left out |
| P12 | Inflation known at the time: lagged by one month; and in plain percent in place of logs |
| P13 | Who answers: column 2 as a logit, average effect; column 2 with a fixed effect for each year of birth |
| P14 | Euro area panel: without one country at a time; without 1999 to 2002; plain country and month clustering |
| P15 | The second measure (Table 3, column 2, inflation): 24 and 36 lags, and circular shifts as in P4 |
| P16 | The size: predicted share at 2% and at 6% inflation, with intervals, and mean plain shares below 2%, 2 to 3%, 3 to 4% and above 4% |

A check that cannot be run is reported as not run, with the reason. Checks are run with every set of controls named here. Looks added after this lock are labelled as added later, whichever way they point.
