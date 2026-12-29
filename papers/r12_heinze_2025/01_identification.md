# Identification: r12_heinze_2025

Drafted by Claude on 29 December 2026 and locked before any estimate was run. No person has checked it (D-051). Seen before the lock: the published paper (through a web tool), every table the authors publish in their package (Tables 1, C.1 to I.8), their code, the codebook, and the data files' variable names, missing counts, summary statistics of village and president characteristics, and counts of quota status by earlier quota, by president's sex and by the digits of the village number. No outcome was tabulated.

## Question
Do village council presidents who hold a seat reserved for women have less say in their council than other presidents?

## Estimand
The average difference between councils whose president's seat is reserved for women in the current term and councils where it is not, 320 councils in three districts of Maharashtra, 2020 to 2021. It compares a woman elected on a quota with whoever is elected without one (77% men). It mixes who gets elected and how that person is treated. It is not an effect of being a woman, and not a judgement on quotas against having no quotas.

## Equation (from the authors' code)
Difference in means, quota minus non-quota. Six measures come from one row per council; standard errors are Neyman (unequal variances) with Welch degrees of freedom. Two measures come from about six notables per council; answers are averaged by council first, then compared the same way. The authors' code computes the degrees of freedom for these two with an extra division by the number of councils. We match it, and also report the standard formula.

## Assumptions for a causal reading
1. The seat is reserved as if by lot. The paper says at random, with replacement, each cycle.
2. Notables, clerks and survey staff judge the same behaviour in the same way for women and men. The measures are judgements, and the survey staff could see who the president was.

## Threats
- The lot looks less than pure in the data: 56% of councils without a quota in the previous term have one now, against 34% of councils that had one (98 of 174, 49 of 146). The authors add this variable as a control in their Appendix I.
- Reservation is drawn inside administrative blocks. The paper compares across all of them.
- Eight measures, all pointing one way, but some are linked (the staff's view of who led the discussion, and the share of time spoken).
- The villages are in three districts of one state.

## Target and grade
Headline: "Perceived most influential", -0.105 (-0.167, -0.043), 320 councils. Chosen before estimating because it is the measure closest to the paper's title; it is one of the smallest gaps, not the largest. Grades as in PROTOCOL section 4.

## Planned checks (each must appear in the write-up)
Significance is judged at 5%, two-sided. "Block" is read from the first two digits of the village number (19 groups; first digit = district). This reading is ours; the codebook does not state it. It fits the count of 100 councils in the one district with attitude questions.

| Id | Check |
|---|---|
| P1 | All eight rows of Table F.1 |
| P2 | Standard Welch degrees of freedom for the two notable measures |
| P3 | Block effects, robust standard errors (HC2), all eight measures |
| P4 | Randomisation test for the headline and the index: 10,000 re-draws of quota status inside blocks, number of quotas per block fixed, seed 12 |
| P5 | The same test inside blocks and by quota in the previous term |
| P6 | Control for quota in the previous term, all eight (the authors' Appendix I) |
| P7 | Control for the village traits that differ at 10% in Table D.1 and are known for all councils or nearly all: share of open-category people, pilgrimage sites, number of earlier women's terms |
| P8 | Several measures at once: Holm and Benjamini-Hochberg over the eight p-values. The authors' note says that all but one pass Benjamini-Hochberg |
| P9 | One index: mean of the eight measures, each standardised by the non-quota councils' mean and standard deviation |
| P10 | One block out at a time, and one district out at a time: range of the headline and of the index |
| P11 | Notables as the unit: regression with standard errors clustered by council |
| P12 | Three groups: quota women (147), non-quota women (39), non-quota men (134). All pairs, headline and index. Descriptive |
| P13 | Equal background: adding age, education, political experience, visits to the council building and to village meetings before election. Share of the gap that remains. Descriptive, because the quota changes who is elected |
| P14 | Notables by sex: the headline gap as judged by women and by men |
| P15 | Randomisation check: earlier quota on current quota with block effects |

A check that cannot be run is reported as not run, with the reason. Looks added after this lock are labelled as added later, whichever way they point.
