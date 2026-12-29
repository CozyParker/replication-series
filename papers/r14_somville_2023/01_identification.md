# Identification: r14_somville_2023

Drafted by Claude on 29 December 2026 and locked before any estimate was run. No person has checked it (D-051). Seen before the lock: the article (through a web tool), the numbers of its Tables 2, 6, 7 and 8, the corrigendum, the package's code and codebook, and from the data the numbers of households by village and offer, of interviews by week, of missing values, and the distribution of the weekly wage. No regression was run.

## Question
Does the offer of a bank account make a poor household's spending on food follow its weekly wage less closely?

## Estimand
Two slopes and their difference: the change in weekly food spending that goes with a change in the household's weekly wage, both as inverse hyperbolic sines (like a logarithm, but defined at zero), within the same household over up to 17 weekly interviews, February to August 2014. The headline is the slope of households offered an account minus the slope of the others. The offer was by lot. The weekly wage was not: each slope alone is a description, and only the difference between the groups rests on the lot.

## Equation (from the authors' code)
asinh(food) = household effect + week effect + d1 x asinh(wage) + d2 x asinh(wage) x offered + error. Standard errors by household (201 groups). 2,685 household weeks. Headline: d2.

## Assumptions for a causal reading of d2
1. The lot was fair: six women and six men per village, half of each offered an account.
2. The offer did not change the wages themselves, how they are timed, or how they are reported. The authors find no change in average income.
3. Households without the offer were not affected by the others' accounts.
4. Neither group was more likely to miss an interview in weeks with high or low wages.

## Threats
- The smoothing analysis is not in the plan the authors registered. They say so.
- The inverse hyperbolic sine makes a week with no wage count as a very large fall. 12% of weeks have no wage. The result may depend on the unit of money and on those weeks.
- Each respondent got 150 rupees per interview, about the middle of the weekly wage distribution. A quarter to a half of all weeks show a wage of exactly 150. The codebook does not say if the payment is in the wage.
- Everyone gets the same 150 rupees, but how much a household earns, and how its wage swings, may differ by chance between two groups of about 100.
- Week effects are the same for all villages; a village's harvest is not.
- Food spending is not food eaten: a household can buy in one week and eat in the next, or eat from its own field.
- Eight spending groups, two income measures. The authors correct for this in families of outcomes.

## Target and grade
Headline: -0.05 (0.02), 2,685 household weeks. Printed with two decimals, so the grade is judged at two decimals. Grades as in PROTOCOL section 4.

## Planned checks (each must appear in the write-up)
Significance is judged at 5%, two-sided. All for the headline unless named.

| Id | Check |
|---|---|
| P1 | All 48 numbers of Table 6, with standard errors |
| P2 | Table 7 Panel B (calories: all, perishable, non-perishable food) |
| P3 | Table 9, corrected Panel A, column 1; Table 2 Panel C, columns for the account and for all liquid savings |
| P4 | Randomisation test: the offer dealt out again inside village and sex groups, 10,000 draws, seed 14; statistic: d2 |
| P5 | Village by week effects in place of week effects |
| P6 | Standard errors by village (17 groups), with a wild cluster bootstrap (Webb weights, 9,999 draws, seed 14) |
| P7 | Rupees in place of the inverse hyperbolic sine, wage and food cut at the 99th percentile |
| P8 | Unit of money: the headline with amounts in hundreds and in thousands of rupees before the transformation |
| P9 | Weeks with a wage only (no zero weeks); and the zero weeks as their own mark: asinh(wage) and a mark for a week with no wage, both times offered |
| P10 | Logarithms of food and wage, weeks with both above zero |
| P11 | The authors' other measure: wage below the household's own median (their Table B16), for food |
| P12 | One village out at a time; one household out at a time: range |
| P13 | All eight spending groups at once: Holm and Benjamini-Hochberg over the eight p-values of d2 in Panel A |
| P14 | Is the wage itself alike in the two groups? Mean, share of weeks with no wage, and spread within the household, compared with village and sex effects |
| P15 | Interviews: number per household by offer, and whether a missed week goes with the wage of the week before, by offer |
| P16 | Food spread over time: the wage of this week and of the week before together (interviews one week apart), each times offered; the sum of the two differences |
| P17 | Women and men respondents apart. Descriptive |

A check that cannot be run is reported as not run, with the reason. Looks added after this lock are labelled as added later, whichever way they point.
