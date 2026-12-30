# Identification: r23_derksen_2025

Drafted by Claude on 30 December 2026 and locked before any estimate was run. No person has checked it (D-051). Seen before the lock: the manuscript and its tables, the authors' code and result files, column names, and the number of past tests that men report, alone and by group of the lot (never tested or tested at least once). Not seen: any link between past tests and later testing by offer.

## Question
Does the offer of a fixed appointment make men in Zomba, Malawi, more likely to take a free HIV test (human immunodeficiency virus)?

## Design
Lot by man. 1,232 men were met at bars and nightclubs between June and September 2019. Four groups: no offer (301), appointment (329), money at stake (295; a man could put half of his study payment at risk and get it back at the clinic), both (307). All men got a voucher for a visit to a clinic. Staff of the study at all 11 clinics recorded the tests.

## Estimand and equation (from the authors' code)
Test = a + b Appointment only + c Stake only + d Both + controls + error. Least squares, robust standard errors (HC1). Column 2 controls: ten answers from before the offers, a mark for corrected numbers of tests, and marks for interviewer, day and preferred clinic. Headline: b. It is the effect of the offer, whether a man took it or not.

## Assumptions
1. The lot was fair.
2. Tests are seen equally well in all groups.
3. One man's offer does not change another man's testing.

## Threats
- Only tests at the 11 clinics with a voucher code are seen. A man who tested without the code counts as not tested.
- An appointment came with a phone call two days before. The effect is that of the whole offer: date, waiting staff member and call.
- Men met late had fewer days left to test before the study ended.
- Ten men who tested gave wrong answers about who they were. The authors count them as not tested.
- Men met in bars, in one city, who agreed to a survey: not all men in Malawi.
- The study sees the test, not better health.

## Target and grade
Headline: 0.159, standard error 0.030, 1,232 men. Printed numbers are those of the manuscript in the package; the journal's may differ. Grades as in PROTOCOL section 4.

## Method
Written again in Python from the package's data file.

## Planned checks (each must appear in the write-up)
Significance is judged at 5%, two-sided.

| Id | Check |
|---|---|
| P1 | Numbers of the manuscript: Tables 2, 3, 4, 6, D5, D6, D7, D9 to D12, without the double lasso columns; Table 2, column 3, is tried with the three controls that the manuscript names; those that cannot be rebuilt are named |
| P2 | Data: groups against the text; whole numbers in the answers by group; same rows twice; balance of the ten controls between the groups |
| P3 | Other standard errors: HC3; by day of the survey; by interviewer |
| P4 | Lot: 9,999 random reorderings of the four groups among all men, and among men met on the same day |
| P5 | Controls: none; all of the authors' further answers added; only the two groups that the headline compares |
| P6 | Outcome: men with wrong answers counted as tested; any use of the voucher |
| P7 | Leave out each interviewer, each preferred clinic and each day in turn |
| P8 | Time: test within 14, 30 and 60 days of the survey; the first half of the days against the second half |
| P9 | Unseen tests: how many men without an appointment would have to have tested unseen before the headline is no longer significant, and before it is zero |
| P10 | The authors' second claim, that appointments work best for men who wanted to put money at stake: the difference with 9,999 reorderings, and as a ratio of testing rates |
| P11 | Holm correction over the three offers of Table 2, column 2 |
| P12 | Size: extra tests for 100 offers, with the interval; share of men who signed up and did not test |

A check that cannot be run is reported as not run, with the reason. Looks added after this lock are labelled as added later, whichever way they point.
