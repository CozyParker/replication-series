# Theory fit (S5T): r07_fleta_asin_2024

Status: RATIFIED by Varun, 2026-12-27 (D-035). Written by Claude, 2026-12-27.
Ratified by: Varun Singoor  Date: 2026-12-27 (message in the project thread). Instruction: keep the replicated paper's theory as the core of the write-up and include the limits.

## Verdict
Not supported. In this data, deeper finance does not go with contracts that pass more risk to the private side, and there is no reliable threshold.

## Theory not tested in the paper
The Day 0 theory: the public sector's cost advantage in bearing project risk shrinks as financial depth rises. Past a threshold private parties bear risk more cheaply, so risk moves to them.
- Public side: a government can spread a project's risk over many taxpayers, so its cost of bearing it can approach zero (Arrow and Lind 1970).
- Private side: where investors cannot diversify well they avoid risky projects, and this eases as an economy develops (Acemoglu and Zilibotti 1997). Using financial depth as the measure of this is our choice.
- Putting the two together as a threshold is our step, not a result of either paper.
The replicated paper has no measure of financial depth in its models.

## Why it could fit the replicated estimates
The paper finds that riskier contracts go with more private investment. If private parties take risk where finance is deep, financial depth could explain both.

## Testable prediction
Contracts pass more risk to the private side where credit to the private sector is a larger share of GDP (Gross Domestic Product), with a jump past some level of credit.

## Test
The tests and the decision rule were fixed in `07_theory_plan.md` before anything was run.
Data: the replication sample with domestic credit to the private sector added from the authors' file. One row per project, because a contract is chosen once: 1,930 projects, 68 countries. Credit runs from 5% to 158% of GDP.

| Test | Prediction | Estimate | p-value | Result |
|---|---|---|---|---|
| T1, main: risk step per 10 points of credit | positive | -0.003 | 0.76 | fails |
| T2: same, within a country over time | positive | 0.040 | 0.25 | not significant |
| T3: jump in the risk step past a credit level (best fit 52%) | positive | 0.296 | 0.16 | not significant |
| T4: curve, credit squared | significant | -0.001 | 0.54 | no curve |
| T5: extra investment per risk step, per 10 points of credit | positive | -0.019 | 0.03 | opposite sign |
| T6: chance of private ownership per 10 points of credit | positive | 0.021 | 0.10 | not significant |

- Without Brazil's BROT (Build-Rehabilitate-Operate-Transfer) rows, no test supports the theory either. T5 keeps its negative sign but is no longer significant (p = 0.11).
- T1 is never significant when any one country is left out (68 runs).
- T1 is precise enough to rule out a large effect. Its 95% range tops out at 0.017 of a step per 10 points, so moving from the lowest to the highest credit level would raise the risk step by at most about 0.3 on the 10-step scale. T2 is less precise and allows up to 0.11 per 10 points.
- T1, T2 and T5 were rebuilt in R with the same estimates.

## Rival that fits better
National template: contract type follows each country's own legal and policy model. Country alone accounts for 15% of the variation in contract type, against 3% for credit alone.
The two largest cases after Brazil go against the theory. In China, where credit is deep (89% to 158% of GDP), 294 of 329 projects are BOT (Build-Operate-Transfer). In India, where credit is much lower (24% to 52%), 216 of 263 are BOO (Build-Own-Operate), which passes more risk to the private side.
This is a description, not a test. Most of the variation is left unexplained by either.

## Limits
- The database holds only projects with private participation. It cannot show governments keeping a project fully public, which is where the theory may matter most.
- Credit to the private sector measures the size of lending, not the price of bearing infrastructure risk. The public cost advantage itself is not observed.
- Contract type is a legal label. The real split of risk also depends on guarantees and tariffs.
- Only 11 countries cross the best-fitting credit level, so the threshold test is weak.
- These are associations, not causal effects.

## Point to settle in the Day 0 record
The Slack canvas states the prediction as a U-shaped cost advantage. The theory itself says the advantage shrinks steadily. The tests follow the theory, and T4 checks for a curve and finds none.

## References
- Arrow, K. J. and R. C. Lind. 1970. "Uncertainty and the Evaluation of Public Investment Decisions." American Economic Review 60: 364-378.
- Acemoglu, D. and F. Zilibotti. 1997. "Was Prometheus Unbound by Chance? Risk, Diversification, and Growth." Journal of Political Economy 105(4): 709-751. https://econpapers.repec.org/RePEc:ucp:jpolec:v:105:y:1997:i:4:p:709-51
- Fleta-Asin, J. and F. Munoz. 2024. Journal of Environmental Management 357: 120650. https://doi.org/10.1016/j.jenvman.2024.120650
