# Write-up: r24_fiala_2025

Drafted by Claude, 30 December 2026.

## Does a bicycle get girls to school? A replication

**Paper:** Fiala, N., Garcia-Hernandez, A., Narula, K. and Prakash, N., "Wheels of Change: Transforming Girls' Lives with Bicycles", Economic Journal; we have not confirmed the volume and pages. We read the working paper of 2022 (Institute of Labor Economics, discussion paper 15076) through a web tool, not in full, and the result tables in the authors' package. We did not read the journal's text.

### The idea
In rural Zambia many girls walk more than an hour and a half to school, one way. Many are teased or whistled at on the way. The paper asks what changes when they get a bicycle.

### Method
100 schools in three districts of Southern Province took part. A lot decided, inside each district: 55 schools got no bicycles, 20 got them free, and in 25 the families paid a small sum for spare parts. The girls were in grades 5 to 7 and lived more than 3 km (kilometres) away. They were asked in July and August 2017, and again from October to December 2018, about a year after the bicycles came.

Our main number is the days of school that a girl says she missed in the past week: girls in bicycle schools less girls in the other schools, with the days missed before held equal. Girls who had to be looked for outside their school were followed up with a chance of one half, so each of them counts about double. We built all numbers again in Python from the authors' cleaned file.

### Result against the paper
| Bicycle schools less other schools | Paper | Ours | Girls |
|---|---|---|---|
| **Days missed in a week (headline)** | **-0.29 (0.09)** | **-0.29 (0.09)** | **1,952** |
| Days late in a week | -1.45 (0.10) | -1.45 (0.10) | 1,952 |
| Minutes to school, one way | -35.08 (3.01) | -35.08 (3.01) | 1,879 |
| Teased or whistled at on the way, share | -0.08 (0.03) | -0.08 (0.03) | 1,954 |
| Left school, share | -0.02 (0.02) | -0.02 (0.02) | 2,448 |

Standard errors are in brackets. The grade is Exact. That word describes the match, not how strong the result is.

We compared 1,016 numbers: Tables 1 to 8, Appendix Tables A.6 and B.1 to B.6, and the 13 numbers of the first column of Table A.5. All are the same at the printed digits. "Printed" means the result files in the authors' package; the journal's tables were not seen. We did not replicate the balance tables, Tables A.7 and A.8, the corrections for many tests (A.9 to A.13), the focus test (A.14), the rest of A.5, costs and figures.

**What it means.** Without a bicycle girls miss 1.0 day of school in a week, with one 0.7. For 100 girls that is 29 days fewer in a week (interval 12 to 45). 46% of the girls without a bicycle missed any day in that week, and 36% of those with one. 26% missed two days or more, and 17% with a bicycle (9 points fewer, p < 0.001).

We searched the web once for an earlier replication by another team and saw none.

### How sure can we be?
**What supports the result**

- **School records say the same.** The girls' own answers are one week long, and a girl with a new bicycle may wish to look diligent. The authors also use the schools' own records, and give no such doubt as their reason in what we read. In 2019 girls from bicycle schools missed 3.8 days fewer in one term and 3.4 days fewer in the next (both p < 0.001; we match both). The records cover fewer girls, 1,644 of 2,467. Of these, 1,521 count in the weighted result, because girls who were not in the second survey have weight zero. Without weights, with all of them, it is 3.5 and 3.4 days (added later). These records have limits of their own; see below.
- **Chance:** we dealt the bicycles again at random among the schools of each district, 9,999 times. A result as large came up in 16 of 10,000 (p = 0.0016).
- **Other errors:** 0.085 without the districts, 0.086 when one school is left out at a time.
- **No single school carries it.** Leaving out one school at a time gives -0.25 to -0.31.
- **Other ways to count:** -0.33 without weights, -0.28 without the days missed before, -0.28 with the authors' eleven controls, -0.29 with marks for the districts. In a model for counts the days missed fall by 29% (interval 13 to 41).
- **Six outcomes at once:** with the Holm correction for the six outcomes of Table 4, days missed (p = 0.006) and days late (p < 0.001) stay clear. The gain in mathematics does not (0.05 before the correction, 0.19 after). The other three are not clear with or without it.
- **Fair lot:** before the bicycles the two groups are alike in days missed, teasing, length of the way, age and wealth. The girls in bicycle schools were in a slightly higher grade (0.07, p = 0.04).
- **Data:** no row and no id appears twice. Nearly all answers are whole numbers, as they should be. The few that are not were filled in by the authors with a regression, and leaving those girls out gives -0.28.

**What to keep in mind**

- **Who answers.** Girls who had left school, or were not found, have no answer on missed days. Counted with weights, 84% of the girls in schools without bicycles have an answer, and 90% (free) and 87% (paid) in the others. The authors handle this with bounds: they take out the highest and the lowest answers in the bicycle schools. That gives -0.43 and -0.28, and we match both. But more than 6 in 10 of those answers are zero, the lowest, so their second bound takes out nobody. When we take out the authors' share, 4.3%, from the zeros, the result is -0.25 (interval -0.42 to -0.08). With 8.9%, the gap in answers without weights, it is -0.22 (interval -0.39 to -0.04). It gets smaller and stays clear. At 12% it is still clear (-0.19), at 15% no longer (-0.16). All of these were added later. If each girl who left school counts as missing five days, it is -0.37.
- **The school records are not blind and not complete.** Head teachers and teachers kept them and knew which schools had bicycles. World Bicycle Relief, which gave the bicycles, coordinated the collection and checked the records of 55% of the schools in 2019 (working paper, read through a web tool). Schools with bicycles have a record for more girls: 71 in 100 against 63 (p = 0.016 and 0.015). When we take out the bicycle girls with the fewest days missed until the shares are equal, the result is still 3.2 and 2.8 days fewer (added later). The records cover 2019, not the week of the survey, so they do not confirm that week.
- **The authors' own plan** of October 2018, in the package, says that school attendance is measured mainly from the school registers of 2018, with the girls' answers beside them. The main number here is the girls' answer. We found no register results for 2018 in the result tables, and no reason in what we read.
- **The order of the questions.** The file marks whether a girl was asked about absence before or after the bicycle. When absence came first, the effect is -0.20 (p = 0.047); when bicycles came first, -0.38 (p = 0.001). The difference, 0.18, is not clear (p = 0.16). It could be chance, but a difference under about 0.36 days can be missed. Later looks: girls without a bicycle who were asked about absence first report 0.14 fewer missed days (p = 0.09), girls with one 0.05 more (p = 0.65). Days late show no such gap (0.09, p = 0.52). The mark is spread alike over both groups (a gap of 0.3 points among girls who answered, p = 0.91). The school records do not depend on this order. We did not see this split in the working paper, but we did not read all of it.
- **Districts.** The effect is -0.41, -0.12 and -0.27 in the three districts. Only the first is clear alone. The second is not (375 girls), and the third is just short of it (p = 0.051). Without the first the whole result is just short of clear (-0.21, p = 0.054).
- **Free or paid** makes no clear difference (0.01, interval -0.18 to +0.21, p = 0.91). That does not show that they are equal.
- **The bicycle is part of a programme** with repairs and local supervisors. The study shows the effect of the whole.

### Does fear close a road more than length?
Our idea, written down before the results: a girl who was bothered on the way before gains most from a bicycle, because it takes her past the trouble. It comes from a study of women in Delhi who choose a worse college to have a safer way there (Borker 2021, abstract only). The step to bicycles is ours.

The start fits. Before the bicycles, girls who had been teased missed 0.31 days more a week than girls who never were (p < 0.001, a link and not a proven cause). A year later that link is small among girls without a bicycle: 0.07 days (p = 0.45, added later). So the idea had less to work with than we thought.

**By our rule: Not supported.** The bicycle does not help teased girls more. The estimate points the other way and is not clear: +0.12 days (interval -0.14 to +0.39, p = 0.36). The theory needs it below zero.

| Before the bicycles | Days missed, no bicycle | Days missed, bicycle | Effect of the bicycle |
|---|---|---|---|
| Never teased (1,271 girls) | 0.97 | 0.66 | -0.33 (-0.51 to -0.14) |
| Teased (679 girls) | 1.04 | 0.83 | -0.20 (-0.46 to +0.05) |

A difference under about 0.4 days a week can be missed, so a smaller gain for teased girls is still possible. Two of our six second outcomes show a gap, in opposite directions. Teased girls gain more punctuality (0.32 days late fewer, p = 0.01), as the theory would have it. But the bicycle keeps them in school less than the others (4 points, p = 0.04). With a correction for six outcomes neither stays clear.

Length does not do better. An hour more on the way changes the effect by +0.05 days (p = 0.57). The authors find the largest gain for girls in the middle third of the way (we match it): -0.28 days beside the shortest third, just short of clear (p = 0.054). A straight line cannot show such a rise and fall, so length is not ruled out.

Being teased was not dealt by lot, and "teased, whistled at or called names" is a wide question. Details in 07_theory.md.

### Limits

- Three rural districts in one province of Zambia, girls in grades 5 to 7 who live more than 3 km from school. It need not hold elsewhere.
- The main number is one week, in the girls' own words, about a year after the bicycles came.
- Missing school less is not the same as learning more. The gain in English is not clear, and the gain in mathematics is just clear alone.
- We take the authors' cleaned file as given. We read their cleaning code but did not run it.
- In the file the group mark of five girls differs from that of their school. Taking the group from the school gives -0.28 (added later).

### Files and sources
Code in 03_code, plan in 01_identification.md and 07_theory_plan.md (locked before any estimate), all matches in 05_comparison.csv. Data: the authors' package, https://zenodo.org/records/18021273, CC BY 4.0 (Creative Commons Attribution). The data themselves are not in our files, because they hold answers of single girls about their lives.

Claude, an AI (artificial intelligence) model, wrote the code and drafted this text. No person has checked the numbers.
