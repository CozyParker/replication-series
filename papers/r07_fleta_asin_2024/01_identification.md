# Identification: r07_fleta_asin_2024

Status: RATIFIED by Varun, 2026-12-27 (D-035). Drafted by Claude, 2026-12-27.
Ratified by: Varun Singoor  Date: 2026-12-27 (decision card in the project thread)

## Question
Do renewable energy projects attract more private investment when the contract passes more risk to the private company?

## Estimand
The average difference in log private investment linked to one step up the 1 to 10 contract-risk scale (TypePPP10). It compares projects with the same period, region, technology and size, and allows each country its own starting level.
It is a conditional association, not a causal effect. We read it as an association.

## Source of variation
Contract type differs across 2,215 projects in 73 countries. It is chosen by governments and companies, not assigned by a rule or a shock.
- Comparisons come from both within and between countries, because the country term is a random intercept, not a fixed effect.
- Most of the variation is between two types: BOT (Build-Operate-Transfer, step 7, 719 projects) and BOO (Build-Own-Operate, step 8, 1,244 projects). They are 89% of the sample.
- Only 22 projects sit at steps 2 to 4.
(Counts worked out from the paper's Table 2.)

## Estimating equation (paper's equation 3, Table 4, Model 3)
LogPI_ijt = b0 + b15 TypePPP10_ijt + g'X_ijt + u_j + e_ij
- i project, j country, t year.
- LogPI: log of (private share in percent x total investment in US$ million).
- X: three period, three region and seven technology indicators, and log capacity.
- u_j: country random intercept, assumed normal and unrelated to the regressors.
- Fit by maximum likelihood with standard errors robust to clustering by country. The paper says "robust" only; both settings are assumptions based on Stata's defaults.
Target: b15 = 0.359, t = 2.36.

## Key assumptions
1. Given X and the country term, contract type is unrelated to anything else that moves private investment. This carries the most weight and is the least secure.
2. The country term is unrelated to contract type and the controls (the random-effects assumption).
3. Each step on the scale has the same effect. Models 4 and 5 relax this with two other spacings.
4. Being in the database, with no missing values, is unrelated to investment once X is held fixed.

## Threats and checks
| Threat | Why it matters | Paper's check | Our check |
|---|---|---|---|
| Project quality drives both | Better projects may get riskier contracts and more money | None beyond the controls | Cannot be removed; state it in the write-up |
| Built-in link | Private share is part of the outcome and tends to be higher in riskier contracts | None | Run log total investment and log private share separately |
| Country differences | Countries that prefer BOO may differ in other ways | Random intercept; GDP (Gross Domestic Product), Checks and renewable share in Model 13 | Country fixed effects |
| Reverse direction | Large investors may negotiate for ownership | Not addressed | Cannot be tested with this data; state it |
| Scale spacing | Steps 1 to 10 may not be evenly spaced | Models 4 and 5 | Contract type as separate categories |
| Rare contract types | 22 projects anchor the low end | Repeated without management and lease contracts, results not printed | Drop steps 2 to 4 |
| A few countries dominate | Brazil, China and India hold about half of the first-pass sample | None | Drop each country in turn |
| Few or uneven clusters | Robust errors can be too small | None | Wild cluster bootstrap on the fixed-effects version |

## What a match would show
A match shows the published number can be rebuilt from free data. It does not show that moving a project to a riskier contract would raise private investment.

---
Note added after the results, 2026-12-27 (Claude; not part of the ratified text):
- "Source of variation" says most of the variation is between BOT and BOO. By count that is true, but the coefficient does not come from there. It comes from BROT (Build-Rehabilitate-Operate-Transfer, step 5), and within it from 130 rows in Brazil.
- 128 of those rows are nine Brazilian utilities entered once for most years between 1997 and 2015. They are repeated rows of the same company, not separate projects.
- Line 11 was reworded on 2026-12-27 with Varun's approval, after the audit.
