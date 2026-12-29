# Identification: r09_becker_2025

Drafted by Claude on 29 December 2026 and locked before any estimate was run. No person has checked it (D-051). Seen before the lock: the paper's published tables, the author's code, and variable names, labels and counts of the data files.

## Question
Do people whose ancestors depended more on herding disapprove of abortion more than other people in the same country?

## Estimand
The average difference in disapproval of abortion, in standard deviations, for one standard deviation more ancestral dependence on herding, between people interviewed in the same country. It is an association. It is causal only under the assumptions below.

## Equation (paper, section 3.3)
y(i,j,c) = a + b * herding(j) + country(c) + e(i,j,c). Person i speaks language j at home; j is matched to a society in the Ethnographic Atlas. OLS (Ordinary Least Squares), standard errors clustered by language (138 groups).

## Assumptions for a causal reading
1. Within a country, groups with more ancestral herding do not differ in other old traits that shape views on abortion.
2. The language spoken at home places a person with the right ancestors.
3. The atlas describes the group before the outcome was shaped by modern events.

## Threats
- Religion: herding groups may have adopted religions that oppose abortion. Religion may also be a channel, so adding it does not settle the matter.
- Few comparisons: most people in many countries share one language, so b may rest on a few countries and languages.
- One question on abortion is a thin measure of concern with women's chastity.
- Historical records differ in date and quality.

## Target and grade
Headline: Table A2 column 1, 0.049 (0.011), N 205,201. Grades as in PROTOCOL section 4. Standard errors follow the paper.

## Planned checks (each must appear in the write-up)
| Id | Check |
|---|---|
| P1 | Table A2 columns 2 to 4 |
| P2 | Table 1 columns 1 to 4: living with the husband's family, insistence on virginity |
| P3 | Table 2 columns 1 and 2: the smaller sample and the land-suitability instrument, with first-stage F |
| P4 | Table 3: add historical plough use |
| P5 | Leave out one country at a time: range of b, and countries that change significance at 5% |
| P6 | Leave out one language at a time: same |
| P7 | Number of countries with any difference in herding between respondents, share of people in them, and how much of the variation each country supplies |
| P8 | Wild cluster bootstrap by language (Webb weights, 9,999 draws, seed 20261229) |
| P9 | Clusters by language and by country at the same time |
| P10 | Every country weighted equally |
| P11 | Outcome as a yes or no: the person gives the strictest answer on the abortion scale |
| P12 | India alone: b across language groups, with the number of languages; no p-value if there are fewer than 10 |
| P13 | Table 1 column 2 without one continent at a time |

Significance is judged at the 5% level. A check that cannot be run is reported as not run, with the reason.
