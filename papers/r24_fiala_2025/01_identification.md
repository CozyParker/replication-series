# Identification: r24_fiala_2025

Drafted by Claude on 30 December 2026 and locked before any estimate was run. No person has checked it (D-051). Seen before the lock: the working paper's text and tables through a web tool, the authors' code and result files, column names, group sizes, answers from before the bicycles (days missed, being teased, length of the way) alone and by group of the lot, and how many girls have an answer on days missed after the bicycles. Not seen: any link between being teased before and days missed after, by group.

## Question
Does a bicycle make girls in rural Zambia miss fewer days of school?

## Design
Lot by school, inside three districts in Southern Province. 100 schools: 55 without bicycles, 20 with free bicycles, 25 where families paid a small sum for spare parts. The girls were in grades 5 to 7 and walked more than 3 km (kilometres) to school. Survey before in July and August 2017, bicycles from September 2017, survey after from October to December 2018.

## Estimand and equation (from the authors' code)
Days missed = a + b Bicycle school + c days missed before + error. Days missed are those of the week before the survey, 0 to 5, as the girl tells them. Weighted least squares: girls who were not found at their school were followed up with a chance of about one half, and count for 1.96. Errors by school, inside the three districts, 97 degrees of freedom. Headline: b.

## Assumptions
1. The lot was fair.
2. The girls who answered are alike in both groups of schools.
3. Girls in both groups tell the truth about missed days equally often.
4. One school's bicycles do not change another school's absence.

## Threats
- Girls who left school have no answer on missed days. 76% of the girls in schools without bicycles have an answer, and 82% to 84% in the others.
- The answers are the girls' own. A girl who got a bicycle may wish to look diligent. The file has a mark that says whether the questions on absence came before those on bicycles, which allows a check.
- Only one week is asked about.
- Missing answers from before the bicycles were filled in by the authors with a regression.
- The bicycle came with a programme: repairs, local supervisors and rules for its use. The effect is that of the whole package.

## Target and grade
Headline: -0.29, standard error 0.09, 1,952 girls. Printed numbers are those of the result files in the package. Grades as in PROTOCOL section 4.

## Method
Written again in Python from the authors' cleaned file, with the survey formula for the errors (schools inside districts).

## Planned checks (each must appear in the write-up)
Significance is judged at 5%, two-sided.

| Id | Check |
|---|---|
| P1 | Numbers of the result files: Tables 1 to 8, A.5, A.6, B.1 to B.6; those that cannot be rebuilt are named |
| P2 | Data: schools and girls by group against the text; whole numbers in the answers by group; same rows twice; days missed before, teasing before and length of the way before, by group |
| P3 | Other standard errors: without the districts; a leave-one-school-out jackknife |
| P4 | Lot: 9,999 random reorderings of the schools inside their districts |
| P5 | Weights: none |
| P6 | Controls: without days missed before; only girls whose answer from before was not filled in; district marks; the authors' eleven controls |
| P7 | Outcome: missed any day; missed two days or more; a count model (Poisson) |
| P8 | Order of the questions: questions on absence before those on bicycles, against after |
| P9 | Missing answers: bounds as the authors build them, and girls who left school counted as missing 5 days |
| P10 | School records: days missed in the first and second term of 2019 (Table 6), as a second source that does not rest on the girls' answers |
| P11 | Leave out each school and each district in turn |
| P12 | Holm correction over the six outcomes of Table 4 |
| P13 | Paid against free bicycles |

A check that cannot be run is reported as not run, with the reason. Looks added after this lock are labelled as added later, whichever way they point.
