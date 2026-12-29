# Identification: r15_ho_2026

Drafted by Claude on 29 December 2026 and locked before any estimate was run. No person has checked it (D-051). Seen before the lock: the final text of the article, the authors' code, the trial's public page, one draft through a web tool, and from the data the number of women by assignment, the column names and the number of rows of the tracking files. No regression was run, and no share of women who started a job was counted.

## Question
If a woman who has never worked for pay is first offered a flexible job, is she then more likely to start a less flexible one?

## Design
1,670 women near Kolkata, not in the labour force. Round 1, by lot: no offer (420) or one of five arrangements, from most to least flexible: home fully flexible, home at fixed hours, home without children beside her, home with both limits, office. Half of the women with a less flexible offer were upgraded by surprise to the most flexible job, and count as such. Round 2, two to three months later, by lot again: one of seven jobs in the same five arrangements, offered to those who answered the last survey (1,524 women).

## Estimand and equation (from the authors' code)
started round 2 job = b1 x (round 1 more flexible than round 2) + b2 x (round 1 equally or less flexible) + round 2 arrangement effects + strata effects + controls chosen by lasso (a method that picks controls) + error. Left out: women without a round 1 offer. Robust standard errors. Headline: b1 among women who had never worked for pay (Table II, columns 3 and 4).

## Assumptions
1. Both lots were fair, and round 2 did not depend on round 1.
2. Answering the last survey did not depend on the round 1 lot in a way linked to later work.
3. The order of the five arrangements is right for most women.
4. The two sums b1 and b2 are averages over different mixes of jobs.

## Threats
- The effect for all women is +4 points and not clear. The headline is one of two groups. One clear and one unclear result do not show that the groups differ.
- The claim is about a step from more to less flexible. If b1 and b2 are alike, any first offer would do. The text reports no test of b1 against b2.
- Women with no record in the round 2 files are counted as not starting.
- The office job let women choose their hours, so the order is not strict.
- All jobs came from the same organisation. The effect may be trust in it.
- An upgraded woman had first been offered a less flexible job.

## Target and grade
Headline: +9 points, p = 0.02, as printed in the text. The text does not say which of the two columns it quotes. Its equation has the chosen controls, so column 4 is the target and column 3 is reported beside it. Judged at whole points and two decimals of p. Grades as in PROTOCOL section 4.

## Method
We run the authors' R code for the choice of controls and for their tables, then write the data build and every regression again in Python. Both results are reported.

## Planned checks (each must appear in the write-up)
Significance is judged at 5%, two-sided. All for b1 among women who had never worked for pay, columns 3 and 4, unless named.

| Id | Check |
|---|---|
| P1 | Every number that the text prints for: take-up in round 1 (five strata-adjusted shares, three raw shares, their p-values), Table II (three effects, two p-values), the figure on inflexible round 2 jobs (shares and p-values), the interacted table (two averages), attitudes (two effects), sample sizes |
| P2 | Table II, all six columns, both rows: our code against the authors' code |
| P3 | Randomisation test: round 1 dealt out again inside strata, 10,000 draws, seed 15; column 3; statistic: b1 |
| P4 | b1 minus b2: is a step down in flexibility better than any other first offer? |
| P5 | Women who never worked against women who had: the difference of the two b1 |
| P6 | Any round 1 offer against none, whatever the order |
| P7 | One round 2 arrangement at a time, and without one arrangement at a time |
| P8 | Without one stratum at a time: range |
| P9 | A fixed short list of controls in place of the lasso: age, Hindu, lives with in-laws, child under 8, years of school |
| P10 | Other meanings of "started": accepted the offer; and the authors' cut-offs of 10, 50 and 100 tasks (digital jobs) |
| P11 | Women without a round 2 record: how many, by round 1 group; result without them |
| P12 | Order of arrangements: fixed hours and no children swapped; no children and both limits swapped; the office left out |
| P13 | Without the upgraded women |
| P14 | Digital and other round 2 jobs apart |
| P15 | Answering the last survey, by round 1 group, all women and women who never worked |
| P16 | Balance of the three groups among women who never worked: the five variables of P9 |
| P17 | The two groups and two rows of Table II at once: Holm correction over four p-values, columns 3 and 5 |
| P18 | Averages over the ten step-down pairs and the fifteen others, among women who never worked, each pair with its own effect: weighted by women, and equally |

A check that cannot be run is reported as not run, with the reason. Looks added after this lock are labelled as added later, whichever way they point.
