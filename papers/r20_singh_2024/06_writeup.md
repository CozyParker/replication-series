# Write-up: r20_singh_2024

Drafted by Claude, 30 December 2026.

## Can we believe school test scores? A replication from Andhra Pradesh

**Paper:** Singh, A., "Improving Administrative Data at Scale: Experimental Evidence on Digital Testing in Indian Schools", Economic Journal 134(661), 2024, pages 2207-2223. We compare with the result tables that the author put in the data package. We could not open the journal's page. We read the working paper of 2020 through a web tool, with gaps.

### The idea
Governments use school tests to see what children know. If teachers give the test on paper in their own class, they may help, or let pupils copy. Does a test on a tablet give a truer picture?

### Method
One district of Andhra Pradesh, February 2019. Pupils of Class 4, about nine years old, took tests in mathematics, Telugu and English. A lot decided the kind of test for 284 groups of neighbouring schools: 196 groups for tablets, 88 for paper.
- **Paper:** the school's own staff gave the test. Other staff marked it.
- **Tablet:** a person from the group of schools brought the tablets. The software chose the booklet.

So the tablet and an outside observer come together, as the author says. The trial cannot tell the two apart.

120 schools were drawn for a second test, and it took place in 117 of them. There an independent team tested the same pupils again, on paper. This is the retest. The gap is the official score minus the retest score of the same pupil, in percent of the questions that all booklets share. We compare the gap in paper and tablet schools. We built everything again in Python from the raw files.

### Result against the paper
Gap in paper schools minus gap in tablet schools, in points:

| | Author's table | Ours | Pupils |
|---|---|---|---|
| **Mathematics (headline)** | **19.73 (4.412)** | **19.73 (4.412)** | **1,650** |
| Telugu | 15.99 (3.663) | 15.99 (3.663) | 1,640 |
| English | 17.70 (2.911) | 17.70 (2.911) | 1,662 |

Standard errors in brackets. All 651 numbers of Tables 1, 2, A1, A2 and D1 match at the printed digits. The grade is Exact. That word describes the match with the author's tables, not how strong the result is.

**What it means.**

| Official score minus retest | Paper schools | Tablet schools |
|---|---|---|
| Mathematics | +17.1 (14.9 to 19.3) | -2.7 (-11.5 to +6.2) |
| Telugu | +11.8 (9.2 to 14.5) | -4.2 (-11.3 to +3.0) |
| English | +15.3 (11.5 to 19.1) | -2.4 (-7.2 to +2.4) |

95% intervals in brackets. On paper, the official scores are too high: 28% above the retest in mathematics, 17% in Telugu and 24% in English. With tablets, the average is not clearly too high or too low. But the interval is wide. In mathematics it still allows 6 points too high or 12 too low. The author says that tablet scores may be a little low because the children do not know tablets.

The difference of 19.7 points in mathematics has an interval of 10.8 to 28.6. That is 0.88 standard deviations of the retest score (0.49 to 1.28); 0.68 in Telugu and 0.75 in English. The smallest differences this design could find are 12.4, 10.3 and 8.2 points.

Without the retest, over 2,432 schools, paper schools score 28.5 points more in mathematics, 21.5 in Telugu and 28.5 in English.

We searched for an earlier replication by another team and found none.

### How sure can we be?
**The main result is strong in every planned check.**
- **A new lot.** We drew the groups again 9,999 times within blocks. In mathematics 0.14% of the draws gave a difference as large, in Telugu 0.18% and in English 0.01%.
- **Few groups.** Only 45 of the 284 groups of schools have a retest: 17 with paper and 28 with tablets. The author's file has 47, because two pupils are matched to schools that were not drawn for the retest. Most likely their pupil numbers are wrong. Without them the differences are 19.7, 16.0 and 17.7 (added after the audit). A test made for few groups (wild cluster bootstrap, 9,999 draws) gives p = 0.004, 0.004 and 0.0001.
- **Three subjects.** With a correction for three tests (Holm) every p is 0.0001 or less.
- **Other ways to count.** Within blocks the differences are 20.4, 14.0 and 18.2. With the same weight for each school they are 20.0, 14.6 and 15.2.
- **The first lot.** After the lot, whole villages got the same kind of test, and that moved 191 schools. No school with a retest was moved. So the results by the first lot are the same, and so are those with the lot as an instrument (a way to use only the part that the lot decides).
- **Single questions.** In paper schools the official test beats the retest on 24 of 24 questions in mathematics, 23 of 24 in Telugu and 29 of 30 in English. In tablet schools it is 5, 3 and 10.

**One weak point: paper schools were also better in the retest.** Their pupils score higher in the independent retest too, by 10.1 points in mathematics (p = 0.0001), 7.5 in Telugu (p = 0.007) and 11.1 in English (p = 0.004). With the same weight for each school it is 10.4, 9.2 and 11.1. The author shows this (Table A1). He names a possible reason: teachers used spare booklets of the paper test for lessons. Before the test the schools were alike in 13 traits (joint test, p = 0.55), but none of the traits is a test score. If booklets were used in this way, the retest is too high in paper schools, and the gap is too small, not too large. If we hold the retest score equal, the difference grows to 27.1, 21.0 and 25.0. But we cannot prove which reason is right.

**Who is missing?** We can match 78% of the tested pupils in tablet schools drawn for the retest, and 74% in paper schools (difference -4.2 points, p = 0.21). In the retest file 13% of the tablet rows and 25% of the paper rows have no pupil number. In a few paper schools (fewer than five) no row has one, so the whole school drops out. All 60 paper schools drawn have a retest, and all but a few (fewer than five) of the 60 tablet schools. In the official files 7 of 12,753 paper rows and 99 of 26,215 tablet rows are left out, because the pupil took no test. We dropped 71 rows with a repeated number, as the author does. In paper schools, matched and other pupils have the same official score in mathematics (-0.1 points); in tablet schools -1.0.

### Who is overstated?
- **Government and private schools.** The difference is there in both: 16.5 and 21.0 points in mathematics, 13.2 and 17.4 in Telugu, 17.1 and 17.8 in English. In this retest sample it does not clearly differ between them (p = 0.55, 0.44 and 0.93). The author finds larger differences for private schools in the scores of all schools (Table A2, which we match).
- **Weak and strong pupils.** By thirds of the retest score it is 21, 30 and 26 points in mathematics, 21, 21 and 20 in Telugu, and 23, 25 and 25 in English. The top third has only 17, 11 and 13 points of room before 100, so its number depends also on tablet pupils who score lower than in the retest. Grouping by the retest score also mixes in chance, so read these numbers with care.

### Can a computer find the odd classes?
The author sorts classes into six groups by average score, spread, likeness of the answers and share of questions left open. One group looks odd: high scores and very similar answers. In paper schools 43%, 41% and 38% of classes are in it (mathematics, Telugu, English), and in tablet schools 5%, 5% and 2%.
- **Rebuilt.** With our own code and six groups, 99% of schools fall on the same side. The share of paper classes flagged depends on the number of groups: 46% to 55% with four, 45% to 54% with five, 39% to 41% with six, 33% to 38% with seven and 30% to 35% with eight. It also depends on the random start of the method. We keep the best of 20 starts. With 100 single starts and six groups the share runs from 33% to 43% in mathematics, 38% to 51% in Telugu and 37% to 39% in English (added after the audit).
- **Does it find overstated classes?** Partly. Among paper schools with a retest, flagged classes are overstated by 24 points in mathematics, and the others still by 12. In Telugu it is 17 and 6, in English 25 and 10. The flag catches 56%, 67% and 59% of the paper schools that are more than 10 points too high. It also has false alarms. In Telugu it marks 22% of the paper schools that are not more than 10 points too high. In the other two subjects it marks fewer than five such schools.
- So "not flagged" does not mean "true score".

### The average is close, a single school may not be (added later)
We added this look after we saw the results. It uses the 98 to 100 schools with five or more matched pupils.

| Mathematics | Paper schools (49) | Tablet schools (49) |
|---|---|---|
| Average gap of the schools | +17.8 | -3.4 |
| More than 10 points too high | 38 | 10 |
| More than 10 points too low | fewer than 5 | 20 |
| Typical distance from the retest (median) | 17.5 | 13.3 |
| Link of official and retest score between schools (1 = perfect) | 0.53 (0.23 to 0.72) | 0.15 (-0.20 to 0.51) |

With tablets the errors go both ways and cancel out in the average. They are not spread by chance: tablet schools of the same group tend to be off in the same direction. On the scale where 0 is chance and 1 is always the same, the likeness of the error is 0.34 in mathematics (p = 0.02), 0.54 in Telugu (p = 0.001) and 0.30 in English (p = 0.04), in 11 or 12 groups. In paper schools it is close to 0. This is why the interval for tablets is so wide. The same person brought the tablets to the schools of a group. So the person, the day or the place may play a part. We cannot say which.

Single schools can still be far from the retest. Chance among pupils alone would give a spread of about 7 points; the spread is 21. In Telugu the link is 0.58 on paper and 0.39 with tablets, in English 0.51 and 0.43. No difference between the two kinds is clear (mathematics -0.38, interval -0.79 to +0.08). So we cannot say that tablets rank schools worse. We can say that this retest does not show that they rank schools better.

Three limits: the retest is not perfect either; the two tests were on different days; and pupil numbers may be wrong for some pupils, which would weaken the link in both kinds. The author makes a related point about ranks, from data on another state, Madhya Pradesh: scores that are too high can still tell something about who is ahead. He warns that this may not last if much depends on the scores.

### Is bending the numbers a shared habit?
**Our theory:** teachers of neighbouring schools hear what others do. So odd classes should come in the same groups of schools (idea from Glaeser, Sacerdote and Scheinkman 1996; the step to schools is ours).

**The verdict of our locked rule is Contradicted.** The rule had two parts.
- **First part: holds, just.** Among 726 paper schools in 98 groups, flagged classes are a little more alike within a group than chance gives: 0.029 on a scale where 0 is chance and 1 is always the same (p = 0.046). If we count only one side of the shuffles and double it, p is 0.07; our plan did not say which way to use. The smallest likeness we could find was 0.044.
- **Second part: points the other way.** If a shared habit of cheating were the reason, paper schools should be more alike than tablet schools. They are less alike. Likeness of the answers is 0.05 in paper schools and 0.26 in tablet schools (difference -0.21, interval -0.35 to -0.06).

**Why?** The likeness belongs to the wider area, not to the group. When we compare only within a block, groups are no more alike than chance, for paper (p = 0.60) and for tablets (p = 0.83, added later). Among tablet schools it goes with the score: with the score held equal it falls from 0.26 to 0.02 (added later). There are two readings. Nearby schools may be alike in how well their pupils do, and paper tests hide a part of that. Or the tablet tests of one group share an error, as shown above. In the retest itself nearby tablet schools are less clearly alike (0.28 in mathematics, p = 0.05; 0.19 in Telugu, p = 0.13; 0.05 in English, p = 0.35; added after the audit). Both may be true. Full results are in 07_theory.md.

### What we did not test
We did not replicate the figures, or the working paper's part on Madhya Pradesh, which is not in the package. We do not know who helped whom in a single school, and we do not say that any teacher cheated. The working paper reports copying and help that observers saw, but in another state, Madhya Pradesh, and not in this trial. This was one round in one district in 2019; the author calls it an open question whether the effect lasts. The trial was registered in June 2020, after the tests. It is about how to measure, not about how to teach.

### What we conclude
The author's numbers are right. When schools gave the test on paper themselves, scores were 12 to 17 points too high. With tablets brought by someone from outside the school, the average score was close to the independent retest. That is a strong result for averages of many schools. For a single school, or a small group of schools, we would still be careful, with either kind of test.

### How this was made
Claude, an AI (artificial intelligence) model, chose the theory and the paper, wrote the code and drafted this page. The identification file and the theory test were locked before any estimate was run, and their checksums were posted in the project's work log at that time. Before the lock we had seen the author's code and result tables. A second software package reproduced the main results. No person has checked the numbers.

Code: https://github.com/CozyParker/replication-series

### Data sources and licences
- Singh, A., replication package, Zenodo. https://zenodo.org/records/10727363. CC BY 4.0 (Creative Commons Attribution). It holds answers of single pupils. We do not publish them again.
- Glaeser, E. L., Sacerdote, B., Scheinkman, J. A. (1996), "Crime and Social Interactions", Quarterly Journal of Economics 111(2): 507-548. We did not read its text.
