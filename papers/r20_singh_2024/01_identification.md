# Identification: r20_singh_2024

Drafted by Claude on 30 December 2026 and locked before any estimate was run. No person has checked it (D-051). Seen before the lock: the working paper through a web tool; the author's code; the author's result tables in the package; column names and row counts of the raw files. We ran nothing on the scores.

## Question
Do tests on tablets give a truer picture of what pupils know than tests on paper that teachers give themselves?

## Design
One district of Andhra Pradesh, 2,462 schools in 284 groups of neighbouring schools (called clusters). Within each block (mandal), a lot chose 196 clusters for tablets and 88 for paper. Then whole villages were given the same kind of test, which moved about 190 schools. In February 2019, Class 4 took tests in mathematics, Telugu and English. On paper, teachers gave the test. With tablets, a person from the cluster brought them. In 120 schools, drawn for this, an independent team tested the same pupils again on paper; 117 took part.

## Estimand and equation (from the author's code)
Gap_i = official score - retest score, in percent of the questions that all booklets share.
Gap_i = a + b x paper_i + error, for pupils with both scores. Standard errors clustered by school cluster, no weights. Paper: the kind of test that was given. Headline: b for mathematics.
a is how much tablet tests overstate. a + b is how much paper tests overstate.

## Assumptions
1. The lot was fair, and moving schools by village did not undo it.
2. The retest is honest, and equally so in both arms.
3. Learning or forgetting between test and retest is the same in both arms.
4. Pupils who took both tests are not chosen in another way in one arm.

## Threats
- In the author's Table A1, pupils in paper schools also score higher in the honest retest, by 8 to 11 points. By chance, by selection, because leaked questions were learnt, or because the retest was not fully clean. The gap takes it out only if it is the same in both tests.
- Only 120 schools have a retest, in few clusters.
- A score near 100 cannot be overstated much.
- A test on a screen may be harder for children who do not know tablets. The constant a tells about this.
- The trial was registered in June 2020, after the tests of 2019 (registry page AEARCTR-0006018).

## Target and grade
Headline: 19.73, standard error 4.412, 1,650 pupils. Printed numbers are those of the author's result tables in the package. The author's code notes five pupils more than in the paper. Grades as in PROTOCOL section 4.

## Method
Everything is written again in Python from the raw files. We do not have Stata.

## Planned checks (each must appear in the write-up)
Significance is judged at 5%, two-sided. "Main results" means Table 2, panel B, three subjects.

| Id | Check |
|---|---|
| P1 | Every number of Tables 1, 2, A1, A2 and D1 in the package |
| P2 | Who is left out: retested pupils without a match, absent pupils, schools without a retest, by arm; duplicates |
| P3 | Lot again: 9,999 new draws of clusters within blocks, for the main results |
| P4 | By the kind of test that the lot gave, not the one that was used; and as an instrument for it |
| P5 | Balance: Table 1 with a joint test; the retest difference of Table A1, with an equal weight for each school |
| P6 | Holm correction over the three subjects |
| P7 | Few clusters: number of clusters with a retest, and a wild cluster bootstrap (9,999 draws); school averages; the retest score as a control |
| P8 | Tablet tests alone: how much may they still overstate or understate (95% interval)? |
| P9 | Private and government schools apart, with a test of the difference |
| P10 | Weak and strong pupils: the gap by thirds of the retest score, with the limit set by a score of 100 |
| P11 | Single questions: on how many is the paper score above the retest? |
| P12 | The flag for odd classes: rebuild it, change the number of groups (4 to 8) and the starting point, and test how well it finds overstated classes among those with a retest |
| P13 | Size: in standard deviations, with intervals; and the smallest gap the design could find |

A check that cannot be run is reported as not run, with the reason. Looks added after this lock are labelled as added later, whichever way they point.
