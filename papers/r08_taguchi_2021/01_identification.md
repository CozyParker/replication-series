# Identification: r08_taguchi_2021

Status: RATIFIED by Varun, 2026-12-28 (D-035). Drafted by Claude, 2026-12-28, before any estimation.
Ratified by: Varun Singoor  Date: 2026-12-28 (decision card in the project thread)

## Question
Are infrastructure projects with development bank support larger than projects without it?

## Estimand
The average proportional difference in total investment between supported and unsupported projects, in the same year and with the same country conditions the year before.
It is a conditional association, not a causal effect.

## Source of variation
Support differs across projects: 1,167 of 8,161 in the paper. Banks and sponsors choose it; no rule or shock assigns it.
The paper has no country fixed effects, so the comparison mixes differences within and between countries.

## Estimating equations (paper's equations 2 and 1, column a)
PPML: I_itk = exp(b'E_i,t-1 + m D_k + v_t) + e_itk. Target m = 0.157, t = 9.745.
OLS: ln I_itk = b'E_i,t-1 + m D_k + v_t + e_itk. Target m = 0.671, t = 12.557.
- i country, t year, k project. I: total investment commitment, US$ million.
- D: 1 if the project has multilateral support.
- E: log GDP (Gross Domestic Product), log GDP per capita, inflation, log exchange rate, budget balance as a share of GDP. All one year earlier, from the IMF (International Monetary Fund) World Economic Outlook.
- v: year fixed effects.
- The paper does not state the standard error type. Our default for the grade is heteroskedasticity-robust; country-clustered errors are reported beside it (D-034). If another type matches the printed t values, the log says so.

## Sample rule
Table 4 gives 8,108 values of the outcome with a minimum of 1, against 8,161 projects. We keep projects of at least US$1 million for the match, and report the result with all projects beside it.

## Key assumptions
1. Given country conditions and year, support is unrelated to other reasons a project is large. This is the least secure: banks may prefer large projects.
2. Each row is a separate project.
3. A blank support field means no support.
4. Projects missing a control do not differ in ways that matter.

## Threats and checks
| Threat | Why it matters | Paper's check | Our check |
|---|---|---|---|
| Banks choose large projects | The gap would exist without any bank effect | None | Cannot be removed; state it |
| Repeated projects | One project counts many times | None | One row per project |
| Projects in a country move together | Standard errors too small | Not stated | Cluster by country; wild cluster bootstrap for the OLS version |
| Country differences | Supported projects sit in different countries | Country controls; region splits | Country fixed effects |
| Outcome scale | Equation 2 uses dollars, but three signs point to logs: Table 2 lists the outcome in logs; 0.671 / 4.21 (mean log size in our copy) = 0.16, close to 0.157; and 53 projects are missing from Table 4, the same number that is below US$1 million (negative log) in our copy | None | Run PPML on dollars and on logs, report both |
| Blank support fields | 426 rows, mostly 2019 and 2020 | Not discussed | Drop them |
| One country dominates | Brazil has 195 of 1,159 supported rows | None | Drop each country in turn |
| Sector and type mix | Transport projects are larger | Splits in columns d to f | Add sector and type indicators |

## Theory test, to be fixed in 07_theory_plan.md before it runs
Theory: development banks replace local credit. Prediction: the support gap shrinks as the country's private credit (share of GDP, one year earlier) rises.
False if the interaction is zero or positive. A negative sign alone would not prove the mechanism.

## Sample counts already checked (no estimation)
| Check | Paper | Our copy |
|---|---|---|
| Rows, 1996 to 2020, investment recorded | 8,161 | 8,186 |
| Countries | 121 | 124 |
| Rows with support | 1,167 | 1,159 |
| Mean investment, US$ million | 227.7 | 228.7 |
| Mean with support, US$ million | 268.4 | 268.8 |

## What a match would show
The published number can be rebuilt from free data. It would not show that bank support makes projects larger.
