# Theory plan: r16_bracha_2025

Drafted by Claude on 30 December 2026 and locked before any estimate was run. No person has checked it.

## Theory
People learn from the inflation that they have lived through. Someone who has lived through years of high inflation keeps an eye on prices, also when inflation is low. So in the same month, at the same inflation rate, people with more inflation in their past should know the rate more often.
Source: Malmendier U, Nagel S. Learning from Inflation Experiences. Quarterly Journal of Economics 131(1):53-87, 2016. Citation confirmed; a 2011 draft was read through a web tool. They explain what people expect, not if people know the rate.
What the authors of our paper did: they ran their monthly regression apart for people who were 25 to 54 years old in 1973 to 1982 and for everyone else, and found the same link with present inflation in both (Table C.1). They do not compare how often the two groups know the rate, and do not use inflation over a person's life.
Rival view, from the authors' 2019 version: people who lived through high inflation may find low rates not worth attention. Then they should know the rate less often.
What would count against the theory: no difference, or people with more inflation in their past say "don't know" more often.

## Data
Inflation lived through, for a person of age A in month t: the average of the 12-month inflation rates ending in t, t-12, t-24 and so on back to the year of birth, where the rate k years back has weight ((A - k)/A)^2. The power 2 is near what Malmendier and Nagel find (their gain of about 3 equals a power of about 2 in their draft). Prices: Consumer Price Index for All Urban Consumers, not seasonally adjusted, monthly from 1913 (Bureau of Labor Statistics, copy on GitHub, datasets/cpi-us). People born before 1914 are left out, since prices are not known for their whole life.

## Test
Sample: the people of column 2 of Table 2, with age, income, sex and college known, born 1914 or later.
T1 (main): "don't know" (0 or 100) on inflation lived through, a fixed effect for each survey month, age, age squared, household income, woman, college. Survey weights. Standard errors clustered by survey month and by year of birth. Prediction: below zero.
T2: T1 with a fixed effect for each year of age in place of age and age squared. Differences between people of the same age in different years then help too, and the month effect still takes out present inflation.
T3: T1 with power 1 and with power 3.
T4: a plain measure: the average inflation rate from age 18 to now; people of 25 or more.
T5: T1 with months of inflation below 2.5% only, and above.
T6: T1 for all people asked, outcome "don't know" at any step of the question on prices.
T7: T1 with the share of "don't know" to the nine other questions as an extra control, and that share as the outcome (it should not move).
T8: T1 for ages 25 to 75.
T9: one standard deviation of inflation lived through, within a month, in points.

## Decision
- Supported: coefficient below zero with p < 0.05 in T1 and in T2.
- Mixed: below zero with p < 0.05 in only one of the two.
- Contradicted: above zero with p < 0.05 in T1. The rival view is then reported as closer to the data.
- Not supported: everything else.
The smallest coefficient that T1 could find with 80% power (2.8 x standard error) is reported beside it. T3 to T9 do not change the verdict.
Within one month, inflation lived through depends on age only, so T1 rests on the shape of the age pattern and on how it moves over 40 years. Age itself is controlled for by a curve only. This is a limit of the test, stated before it is run.
