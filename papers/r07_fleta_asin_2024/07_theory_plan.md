# Test plan for the theory file, fixed before any test was run
Written by Claude, 2026-12-27. Only the coverage and range of the credit variable had been looked at.

## Theory
The Day 0 theory: the public sector's cost advantage in bearing risk shrinks as financial depth rises; past a threshold private parties bear it more cheaply, so risk moves to them.

## Variables
- Financial depth: domestic credit to the private sector, percent of GDP (Gross Domestic Product), same year, from the authors' file. Unit: 10 points.
- Risk carried by the private side: TypePPP10, the paper's 1 to 10 scale.
- Controls: log GDP per capita, period, region, technology, log capacity. Country random intercept, maximum likelihood, errors clustered by country, as in the replication.

## Sample
A contract is chosen once, so the unit is one row per project name (first year). The all-rows sample is reported beside it. Every test is repeated without Brazil's BROT rows.

## Tests
| Number | Test | Prediction |
|---|---|---|
| T1, main | TypePPP10 on credit | positive, p below 0.05 |
| T2 | T1 with country fixed effects (change within a country) | positive |
| T3 | Threshold: a jump in TypePPP10 when credit passes a level g, credit kept in the model, country fixed effects; g searched between the 10th and 90th percentile; p-value from a wild cluster bootstrap of the largest test statistic | jump positive, p below 0.05 |
| T4 | T1 with credit squared (the U shape on the Slack canvas means private risk rises after a turning point, or falls first) | curve significant, turning point inside the data |
| T5 | Paper's Model 3 plus credit, TypePPP10 x credit | interaction positive: riskier contracts bring more money where credit is deep |
| T6 | Outcome changed to private ownership (BOO, Build-Own-Operate, or merchant: 1, else 0) | positive |

## Decision rule
- Supported: T1 and T3 both pass, and T1 keeps its sign and p below 0.05 without Brazil's BROT rows.
- Partly supported: only one of T1 and T3 passes, or T1 passes only with Brazil's BROT rows.
- Not supported: neither passes.
Leave-one-country-out is run on T1.

## Rival
National template: contract type follows each country's own legal model, not its financial depth. Compare how much of the variation in TypePPP10 is explained by country alone with how much is explained by credit.
