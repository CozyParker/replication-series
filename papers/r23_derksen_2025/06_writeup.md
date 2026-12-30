# Write-up: r23_derksen_2025

Drafted by Claude, 30 December 2026.

## Does an appointment get men to take a test? A replication

**Paper:** Derksen, L., Kerwin, J., Ordaz Reynoso, N. and Sterck, O., "Healthcare Appointments as Commitment Devices", Economic Journal 135(665), 81-118, 2025. The journal's page is closed to us. We read the manuscript of 10 June 2024 that is in the authors' package.

### The idea
Many people want to do something for their health and put it off. A penalty can help: pay a sum, and get it back only if you do it. But many who agree to that do not go and lose the money. The paper asks if a plain appointment can do the same job.

### Method
In 2019 the team met 1,232 men in bars and nightclubs in Zomba, a city in Malawi. Each man answered a survey and got a voucher of 500 kwacha (about 0.69 US dollars) for a visit to a clinic. The test for HIV (human immunodeficiency virus) is free. Then a lot gave each man one of four offers:

- **No offer** (301 men).
- **Appointment** (329 men): choose a clinic, a day and an hour. A member of staff calls two days before.
- **Stake** (295 men): put 1,000 kwacha, half of the payment for the survey, at risk. The man gets it back when he comes to a clinic.
- **Both** (307 men).

Staff of the study at all 11 clinics in and around the city wrote down who came and who took the test. Our main number is the share of tested men in the appointment group less the share in the group without an offer, with the controls of the paper's column 2. Every man who got the offer counts, also if he said no. We built all numbers again in Python from the authors' file.

### Result against the paper
| Tested, less the group without an offer | Paper | Ours | Men |
|---|---|---|---|
| **Appointment only (headline)** | **0.159 (0.030)** | **0.159 (0.030)** | **1,232** |
| Stake only | 0.082 (0.029) | 0.082 (0.029) | 1,232 |
| Both | 0.175 (0.031) | 0.175 (0.031) | 1,232 |
| Appointment, for a man who signed up | 0.240 (0.043) | 0.240 (0.043) | 1,232 |

Standard errors are in brackets. Without an offer 11.3% of the men tested. The grade is Exact. That word describes the match, not how strong the result is.

We compared 347 numbers of Tables 2, 3, 4 and 6 and Appendix Tables D5, D6, D7, D10, D11 and D12, without the columns with double lasso (a method that picks controls by itself). All are the same at the printed digits. (One first differed, 667.5 for us and 680.5 in the manuscript. The audit found that we had taken it from the wrong regression.) Eight of the 347 are only in the authors' result file and not in the manuscript.

For the double lasso column of Table 2 we used the three controls that the manuscript names. The three effects are 0.155, 0.082 and 0.174, against 0.154, 0.085 and 0.175. So 8 of 15 numbers are the same at the printed digits, and the others differ by 0.004 at most. Table D9 repeats Table 2 with p-values from reorderings; they stand side by side below. We did not replicate Table 1 (a list of other studies), Table 5 (costs), Tables D3 and D4 (we made our own comparison of the groups), Table D8 (repeated random splits), the other double lasso columns, the q-values (p-values corrected for many tests) and the figures.

The authors' own plan put first a shorter form of the table, which joins the groups. There, any offer of an appointment adds 0.127 (Table D5, which we match). They explain in Appendix E why they now lead with the longer form.

**What it means.** For 100 men who are offered an appointment, 16 more take the test (interval 10 to 22). Two in three men (67%) signed up for one. Of those, 63% were not seen to take the test. They lost no money. Of the men who put money at stake, 59% did not come and lost it (added later; the paper reports it too).

We searched for an earlier replication by another team and found none.

### When does the effect appear?
In the first two weeks there is no difference: 9.7% of the men with an appointment have tested, and 10.0% of the men without an offer. After that almost nobody without an offer comes, and men with an appointment keep coming.

| Tested within | No offer | Appointment | Stake | Effect of the appointment |
|---|---|---|---|---|
| 14 days | 10.0% | 9.7% | 18.0% | 0.006 (p = 0.81) |
| 30 days | 11.0% | 20.1% | 19.3% | 0.101 (p < 0.001) |
| the end of the study | 11.3% | 26.4% | 19.3% | 0.159 (p < 0.001) |

The checks at 14, 30 and 60 days were planned for the appointment; at 60 days it is 0.137 (p < 0.001). The stake and the shares by group were added later. The survey ran from 21 June to 25 July 2019 and the last test was on 27 September. So the men met last were followed for about 64 days, the men met first for about 98. The stake works at once, the appointment later, and it ends higher. This fits what the authors show: men with an appointment test later, and half of those who tested came on the very day of the appointment (53% of 72 men for whom the date is known; added later).

### How sure can we be?
**What supports the result**

- **Other standard errors:** 0.031 (HC3), 0.032 by day of the survey, 0.029 by interviewer. p below 0.001 with each.
- **Chance:** we dealt the four offers again at random 9,999 times. No deal gave an appointment effect as large. The same is true if we deal only among men met on the same day. The authors drew their lists by interviewer and day; dealing inside those 252 cells (added later) gives p = 0.0001 for the appointment and 0.007 for the stake.

| p-value from reorderings, with controls | Authors, 1,000 (Table D9) | Ours, 9,999 among all men | Ours, 9,999 inside each day |
|---|---|---|---|
| Appointment only | 0.000 | 0.0001 | 0.0001 |
| Stake only | 0.020 | 0.012 | 0.011 |
| Both | 0.000 | 0.0001 | 0.0001 |
| Appointment less stake (added later) | 0.012 | 0.017 | not run |

- **Other controls:** 0.151 with none, 0.173 with all other answers of the survey, 0.162 with only the two groups that we compare.
- **Fair lot:** the groups are alike in the ten answers that the paper uses as controls (the smallest p is 0.145, for the wish to put money at stake).
- **No single place or person carries it.** Leaving out one interviewer at a time gives 0.144 to 0.173, one clinic 0.135 to 0.183, one day 0.144 to 0.169. All clear.
- **Wrong answers:** the authors count men who did not answer the security questions well as not tested. Counting them as tested gives 0.157. This check is smaller than it sounds: the manuscript speaks of ten men, but in the file the result changes for fewer than five. With any use of the voucher as the outcome it is 0.168.
- **Three offers at once:** with the Holm correction all three stay clear (p of 0.005 or less).
- **Data:** no two men have the same answers. All answers are whole numbers but for a few cells that hold an average. For past tests these cells carry a mark, which is among the controls; the file does not say why they were replaced.

**What to keep in mind**

- **Tests that were not seen.** Only tests at the 11 clinics that the team could link to a man count. If men without an offer had tested unseen, and men with an appointment had not, 28 such men (9% of the 301) would make the result unclear, and 48 (16%) would bring it to zero. In the group without an offer 34 men were seen to test. The authors discuss this risk and find it uncommon in their records. They argue that it should work the other way: unseen tests are more likely where more men test, so in the appointment group, and that would make the effect look too small. They add that men with money at stake have a strong reason to show the voucher, and that the group with both offers still tests far more than the group with the stake alone.
- **Early and late.** Men met in the first half of the days show 0.110, men met in the second half 0.216. Both are clear; the difference is not (p = 0.08). It depends on where the days are cut: one day later it is 0.134 and 0.193 (p = 0.33), and a straight trend over the days shows no clear change (p = 0.50; both added later).
- **The offer is a bundle.** A date, a waiting member of staff and a phone call two days before come together. The study cannot say which of them works. The authors say so too, and argue that the call alone does not explain it.
- **The end of the study.** The count stops in late September 2019. We cannot see if men without an offer tested later.

**For whom does it work best?** The authors say that appointments work best for men who wanted to put money at stake. In points that is so: 0.196 against 0.093, difference 0.104 (interval 0.0005 to 0.207, p = 0.049; without controls 0.113, p = 0.047 with 9,999 reorderings). It is just clear. The case for it: all men were asked about the stake before the lot was shown, the authors had fixed this split in their plan before they had the outcomes, and it stays under 5% after their correction for many tests (q = 0.044). The case for care:

- In the authors' other version, which joins the groups with an appointment, the difference is 0.069 and not clear (standard error 0.044; their Table D6, which we match).
- Men who wanted the stake test more often with neither an appointment nor money at stake, too: 14.1% against 9.7%. As a ratio, the appointment multiplies testing by 2.4 for them and by 1.9 for the others, and that difference is not clear (p = 0.42).

### Does a habit need no date?
Our idea, written down before the results: someone who has tested many times will do it again without help, so an appointment helps most those who have seldom tested. It comes from a study of plans for flu shots (Milkman and others 2011, abstract only); the step to past tests is ours.

**By our rule: Not supported.** The effect hardly changes with the number of past tests: +0.021 for one standard deviation more (interval -0.038 to +0.080, p = 0.49). The theory needs it below zero.

| Past tests | No offer | Appointment | Effect, with controls |
|---|---|---|---|
| 0 to 3 (629 men) | 6.8% | 21.9% | 0.159 |
| 4 or more (603 men) | 16.4% | 30.8% | 0.153 |

One half of the idea holds: without an offer, men with many past tests test more often (p = 0.02 with no controls; 0.06 in the planned run with controls; 0.04 in a run added later that leaves out the paper's own two answers on past tests). But an appointment adds about 15 points in both groups. As a ratio that is 3.2 times against 1.9 times (these two numbers were added later), and the planned test of the ratio is not clear either (p = 0.34 for one standard deviation of past tests). The authors report that the offers work better, in points, for men who are more likely to test anyway. Past tests alone do not show that. Details in 07_theory.md.

### Limits

- Men met in bars in one city, who agreed to a survey. The result need not hold for other people or other kinds of care. The authors say this too.
- The voucher and the survey reached all men. The numbers say what an appointment adds to them.
- The study measures the test, not health. The authors find weak signs that more men learned that they have HIV; the numbers are very small, and we match them (Table 6).
- Past tests are what men remember, and they were not dealt by lot.
- We take the authors' file as given. The filled-in survey forms are not in the package.

### Files and sources
Code in 03_code, plan in 01_identification.md and 07_theory_plan.md (locked before any estimate), all matches in 05_comparison.csv. Data: the authors' package, https://zenodo.org/records/13145316, CC BY 4.0 (Creative Commons Attribution). The data themselves are not in our files, because they hold answers of single men about their health.

Claude, an AI (artificial intelligence) model, wrote the code and drafted this text. No person has checked the numbers.
