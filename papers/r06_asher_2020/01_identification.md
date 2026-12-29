# Identification: r06_asher_2020

Status: RATIFIED by Varun, 2026-12-29 (D-035), decision card in the project thread. Drafted by Claude, 2026-12-29, before any estimation.
Paper: Asher and Novosad (2020), "Rural Roads and Local Economic Development", American Economic Review 110(3): 797-823.

## Question
Does a new paved road move a village's workers out of agriculture?

## Estimand
The effect of a new PMGSY (Pradhan Mantri Gram Sadak Yojana) road on the share of a village's workers whose occupation is agriculture, about four years after the road.
It holds for villages near the population cut-off that got a road because they were above it. It says nothing about larger, smaller or already connected villages.

## Source of variation
PMGSY gave priority to unconnected villages above 500 or 1,000 people in the 2001 Census. Villages just above and just below the cut-off should be alike, except for the chance of a road. Priority raised that chance; it did not guarantee a road. So this is a fuzzy RD (Regression Discontinuity).

## Estimating equations (local linear, two-stage least squares)
First stage: Road_vj = g0 + g1*1{pop >= T} + g2*(pop - T) + g3*(pop - T)*1{pop >= T} + g4'X_v + mu_j + e_vj
Second stage: Y_vj = b0 + b1*Road_hat_vj + b2*(pop - T) + b3*(pop - T)*1{pop >= T} + b4'X_v + eta_j + u_vj
- v village, j district by cut-off group. Y: share of workers in agriculture (SECC, Socioeconomic and Caste Census, 2012).
- Road: new road by 2012, the variable the paper's data file calls r2012.
- X, all 2001 or 2002: primary school, medical centre, electricity, distance to town, irrigated share, log farm land, literacy share, Scheduled Caste share, and three household shares from the Below Poverty Line census (owns land, subsistence farming, income above 250 rupees a month).
- Triangular kernel, bandwidth 84 people, heteroskedasticity-robust standard errors.
- The paper's text also lists the baseline share of workers in agriculture as a control. Two public R versions of the authors' code do not include it. We run the code's list for the grade and report the other beside it.

## Targets
| Result | Table | Estimate | Standard error | N |
|---|---|---|---|---|
| Share of workers in agriculture (headline, graded) | 5, col 1 | -0.092 | 0.043 | 11,432 |
| Share in manual labour | 5, col 2 | 0.072 | 0.043 | 11,432 |
| First stage, bandwidth 80 | 2 | 0.217 | 0.017 | 11,099 |

## Sample rule
Villages in Chhattisgarh and Madhya Pradesh (500 and 1,000) and in Gujarat, Maharashtra, Odisha and Rajasthan (500); no paved road in 2001; population within 84 of the cut-off; population close to the same (ratio 0.8 to 1.2) in the two sources matched.

## Key assumptions
1. Nothing else that affects work changes at the same cut-off.
2. Villages could not choose their 2001 population count.
3. Being above the cut-off affects work only through the road.
4. No village lost a road because it was above the cut-off.

## Threats and checks
| Threat | Paper's check | Our check |
|---|---|---|
| Villages sorted around the cut-off | Density test, -0.01 (0.05) | Repeat it; drop villages within 2, 5 and 10 people |
| Villages differ before the road | Balance table | Repeat it |
| Result depends on the bandwidth | Bandwidths 60 to 110 | 40 to 160, and linear against quadratic |
| Standard errors too small | Robust only | Cluster by district beside it |
| One state drives it | Not seen in the text we read | Drop each state in turn |
| Weak signal in 2SLS (two-stage least squares) | First-stage F statistic | Add an Anderson-Rubin confidence interval |
| "Agriculture" may hide a move from own farm to paid farm work | SECC manual labour is labelled as excluding agriculture; the paper says SECC gives no further detail | Independent Census test below |

## Independent Census test
The 2011 Census counts cultivators and agricultural labourers separately. The paper's text, as far as we found, does not report this as a check. We hold these files (SHRUG 2.2).
- Outcomes: cultivators, agricultural labourers, and both together, each as a share of all workers in 2011; also for men and women.
- Road: new PMGSY road finished before March 2011. Same cut-offs, bandwidth and kernel. The three poverty-census controls are not in our files, so they are left out; the 2001 share of the same outcome is reported with and without.
- Reading: a fall in both together supports the paper. A fall in cultivators with an equal rise in labourers would mean work changed inside agriculture. A wide interval means the test cannot tell, and we would say so.
- The Census was taken about a year before SECC, so fewer roads were finished.

## Data
| Part | Source | State |
|---|---|---|
| Headline | Authors' package, openICPSR 109703 V2 | Needs Varun's sign-in. It is the only source of the headline outcome, so opening it now is allowed (PROTOCOL 7) |
| Census test | SHRUG 2.2, CC BY-NC-SA 4.0 | On the computer |

## Sample counts already checked (no estimation)
| Check | Paper | SHRUG 2.2 |
|---|---|---|
| Villages within 84 of a cut-off, no paved road in 2001 | 11,432 after matching | 17,046 before matching |
| Of these, new road finished before March 2011 | not stated | 24.9% |

## What a match would show
A match on the authors' own file shows that the published number follows from their data and code. It does not test how the data were built. The Census test and the stress tests are our own contribution. Another person has already reported an exact match in R (github.com/ananyadesign24/rural-roads-replication), and we should cite it.
