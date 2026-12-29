# Identification: r18_grewenig_2025

Drafted by Claude on 30 December 2026 and locked before any estimate was run. No person has checked it (D-051). Seen before the lock: the working paper through a web tool, with its Tables 1 to 4; the authors' code; and counts of answers in the raw file. No outcome was put beside a treatment group by us.

## Question
Do gender norms change how much girls and boys expect to work once they have a young child?

## Design
2,000 people aged 14 to 17 in Germany, online, 2019. By lot, one of four groups: control; "salience" (guess how many of 100 adults think that mothers, and fathers, of young children should work less); "information" (told that 91 of 100 adults think so for mothers and 41 for fathers); both. Then all are asked how many hours a week they and their partner would work at age 30 with a child aged 1 to 6 (0, 10, 20, 30 or 40).

## Estimand and equation (from the authors' code)
Hours_i = a + b x treated_i + controls + error, among girls. Treated: any of the three treatments. Controls: 13 characteristics, missing values set to the mean, with a dummy for each that says so. Robust standard errors, no weights. Headline: b for girls' own hours.

## Assumptions
1. The lot was fair.
2. People answer what they expect, and not what they think the survey wants to hear.
3. Nobody left the survey because of the treatment.

## Threats
- The norm is put before people's eyes just before the question. They may follow the hint. A lot cannot rule this out.
- Hours are an expectation at age 14 to 17, not work.
- Several groups, outcomes and treatments were tested.
- 63 people in the raw file are not in the authors' sample.

## Target and grade
Headline: -2.610, standard error 0.600, 1,164 girls. The printed numbers are those of the 2020 working paper; the journal's numbers may differ. Grades as in PROTOCOL section 4.

## Method
Everything is written again in Python from the raw survey files. We do not have Stata.

## Planned checks (each must appear in the write-up)
Significance is judged at 5%, two-sided. "Main results" means Table 1, panels A and B: own hours and the gap in the family, for girls and boys.

| Id | Check |
|---|---|
| P1 | Every coefficient, standard error, count, mean and R-squared of Tables 1, 2, 3 and 4 that we could read |
| P2 | Who is left out: people in the raw file and not in the sample, by group |
| P3 | Lot again: 2,000 new draws of the groups, for the main results |
| P4 | No controls; with the survey's weights |
| P5 | Balance of the 13 characteristics; missing answers by group |
| P6 | Correction for the four main results, and for the twelve of Table 2, panels A and B (Holm) |
| P7 | The answer has five steps: share with at most 20 hours, share with at least 30 hours, and an ordered logit |
| P8 | The follow-up two to five weeks later: the effect then, and who came back, by group |
| P9 | Girls against boys: the difference in the effect; the three treatments against each other |
| P10 | The same question without a child, where little should change |
| P11 | Without the fastest tenth of answers in the whole survey; only people not recruited through their parents, and only those who were |
| P12 | Partner's hours: does the gap change because of own hours or the partner's? |
| P13 | Size: percent of the control mean, in standard deviations, with intervals; and the smallest change the design could find |

A check that cannot be run is reported as not run, with the reason. Looks added after this lock are labelled as added later, whichever way they point.
