# Write-up: r15_ho_2026

Drafted by Claude, 30 December 2026.

## Can a job from home open the door to a stricter one? A replication

**Paper:** Ho, L., Jalota, S., Karandikar, A. (2026), "Bringing Work Home: Flexible Work Arrangements as Gateway Jobs for Women in West Bengal", Quarterly Journal of Economics 141(4): 3037-3094. https://doi.org/10.1093/qje/qjag045. We read the final text in the authors' package, under CC BY 4.0 (Creative Commons Attribution). Later we read the main table, and most of the text, of the journal version on the first author's page, through a web tool. Table numbers here are those of the journal version.

### The idea
Many women in India who would like to earn money do not work for pay. Most jobs ask them to leave home at fixed hours. The authors ask if a flexible job from home can be a first step towards a stricter one.

### Method
The study had two lots. 1,670 women near Kolkata took part. None was in the labour force, and 69% had never worked for pay. In the first lot, 420 women got no offer. The others were offered a month of paid work on a phone app, in one of five forms: from home with full freedom, from home at fixed hours, from home without children beside them, from home with both limits, or in an office. Two to three months later, a second lot offered each of 1,524 women one of the five forms again, for another month. Some of these jobs were sewing or making jewellery.

A "step down" means that the first job was more flexible than the second. The authors compare women with a step down, and women with any other pair of jobs, with women who got no first offer. They compare women whose second offer was of the same form, within the same area and group.

We ran the authors' R code for the choice of control variables and for their tables. Then we wrote the data build and every regression again in Python. The two agree to ten decimals.

### Result against the paper
Share who started the second job, step down against no first offer, in percentage points:

| | Paper | Ours | 95% interval, ours |
|---|---|---|---|
| **Women who had never worked for pay (headline)** | **+9 (p = 0.02)** | **+8.6 (p = 0.023)** | **+1.2 to +16.0** |
| Women who had worked before | -2 (p = 0.69) | -2.3 (p = 0.69) | -13.7 to +9.0 |
| All women | +4, not significant | +4.1 (p = 0.19) | -2.0 to +10.2 |

All 40 printed numbers that we planned to rebuild match: 28 shares or effects, 9 p-values and 3 counts. Six of them, on attitudes and on the p-values of one figure, come from the authors' own code, run by us; we did not rewrite those. The grade is Exact.

The finished tables are not in the package. So we first compared with the numbers printed in the text, as our plan says. The separate check of this page then found the journal version, and we read its Table III too. All 12 effects and all 12 standard errors in it match ours at two decimals, and so do the numbers of women. For the headline the table prints 0.09 with a standard error of 0.04. Ours is 0.086 with 0.038.

The first lot shows a large effect, which also matches: 48% of the women who were offered the most flexible job started it, 14% of those offered the office job.

We searched for an earlier replication by another team, once before and once during the separate check, and found none.

### How sure can we be?
**It is not just luck of the draw.** We dealt the first lot out again 10,000 times on paper. A difference as large as the real one came up in 2.1% of the draws. It is significant without any one of the 25 areas and groups of the lot (+7.8 to +11.5), with a short fixed list of controls (+8.9, p = 0.018), and without the women whose first job was upgraded by surprise (+9.4, p = 0.037).

**The step down seems to matter, not just any first job.** Women with another pair of jobs were no more likely to start than women without a first offer (-1.2, p = 0.78). The two groups differ (+9.9, p = 0.017; 9.6 and p = 0.021 with the chosen controls). Any first offer, whatever its form, gives +4.4 (p = 0.20). The authors make such comparisons one cut-off at a time (Figure III), not over all forms. For office second jobs, 23.7% started after a flexible first job and 11.8% after an office job (p = 0.049). With only full freedom counted as flexible, it is 40.4% against 33.8% (p = 0.18, from their code). We add the test over all forms. It speaks for the authors' reading.

**But the effect is not clear for everybody, or everywhere.**
- For all women it is not significant, as the authors say. One clear and one unclear group does not prove that the groups differ. The difference between them is +11.0 (p = 0.11), or +12.2 (p = 0.066) in a simpler model.
- With a strict correction for four results at once (Holm), p rises from 0.021 to 0.082.
- It is largest when the second job is from home without children beside her (+21.9, p = 0.012). Without these jobs it is +5.3 (p = 0.20). For office jobs alone it is +8.4 (p = 0.15), and without office jobs also +8.4 (p = 0.097). For jobs from home at fixed hours it is -1.7 (p = 0.86), and with both limits +3.4 (p = 0.73). We cannot say that the second jobs differ (p = 0.21).

### Saying yes, or starting?
We looked at how the 9 points come about. The authors' files record both who said yes to the second offer and who then started. The paper reports only starting. The first check below was planned. We added the others after we had seen its result. The comparisons with other first jobs were asked for by the separate check.

Among women who had never worked, and against no first offer, a step down made **no clear difference to saying yes**: +0.8 points (p = 0.83; +1.0, p = 0.79 with the chosen controls). It made a clear difference to **what came next**. Fewer women said yes and then did not start: -7.9 points (p = 0.003; -7.6, p = 0.004 with the chosen controls; 0.0007 when the lot is redrawn).

Plain shares, for second jobs that were not fully flexible:

| First offer | Said yes | Started |
|---|---|---|
| More flexible than the second (436 women) | 45% | 39% |
| Equal or stricter (137 women) | 45% | 35% |
| None (182 women) | 45% | 31% |

**But this is not special to a flexible first job.** Women with another first job also drop away less. In points, with p in brackets:

| | Started | Said yes | Said yes, did not start |
|---|---|---|---|
| Step down, against no first offer | +8.7 (0.021) | +0.8 (0.83) | -7.9 (0.003) |
| Another first job, against no first offer | -1.2 (0.78) | -6.7 (0.10) | -5.5 (0.066) |
| Any first offer, against none | +4.4 (0.20) | -2.5 (0.47) | -6.9 (0.006) |
| Step down, against another first job | +9.9 (0.017) | +7.5 (0.074) | -2.4 (0.34) |

The last row matters most for the authors' idea. It asks what a flexible first job does that another one does not. About three quarters of that gap lies in saying yes, though that part alone is not clear. After another first job, women say yes less often. Among women who had never worked that is not clear; for all women it is (-10.0, p = 0.002), and for women who had worked (-17.0, p = 0.002).

So we read it like this. Any first job seems to help women to go through with the next one. A flexible first job may also keep them from turning a stricter one down, as another first job seems to do. The second part is less certain.

The authors name a change in attitudes as the main reason: after the first job, women, and most of all women with more traditional views, held less traditional views on women's roles. We match those effects (0.06 and 0.11 standard deviations). They argue against skills in using the app, because the effect is not smaller in the jobs without it. Our split does not test their explanation. Knowing what the work is like could also explain why fewer women drop away. So could trust in the organisation, which ran both rounds; the authors say that they cannot rule that out. In second jobs on the app the whole effect is in fewer women who drop away (-9.6, p = 0.002). In the other jobs it is spread over both steps and neither is clear.

Two more looks, also added later. Among women who said yes, a step down raises the share who started by 16.7 points (p = 0.001), but these women are no longer a random group. And 49% of the women with a step down had begun their first job, against 32% of the women with another first job. So more of them had some experience.

Three limits:
- The interval for saying yes is wide, from -6.9 to +8.5 points. A real effect on saying yes could hide in it.
- 562 of the 1,524 women have no record of an answer in the second round, 400 of them among women who had never worked. The authors count them as not starting, and we count them as not saying yes. Records are rarer for the stricter jobs (43% for the office, 81% for full freedom), so most of these women probably turned the job down early. Without a record are 45% of the women with a step down, 31% with another first job and 37% with none. These shares mix different second jobs. For the same second job, the chance of having a record does not differ clearly between a step down and no first offer (+0.8, p = 0.84). Among women with a record the effect is larger (+14.2, p = 0.006).
- This does not contradict the paper, which defines take-up as starting. It is about how to read it.

### Do small steps carry further?
We added a test of a theory. Near goals build confidence, and far ones do not (Bandura and Schunk, 1981). So a first job should help most when the second is only one step harder. The authors print one effect for each pair of jobs, but we found no test of the size of the step in the text. We fixed ours in writing before any estimate.

The theory is not supported. Per extra step the effect changes by -0.4 points (p = 0.84; 0.84 when the lot is redrawn). By size of the step it is +8.1, +14.8, +2.7 and +9.5 points for one to four steps; only the second is significant. With the chosen controls, for all women, and for women who had worked, there is no trend either (-0.5, +0.2 and +1.7; all p > 0.6). Leaving out one form of second job at a time, the change runs from -4.8 to +1.2 and is never significant.

A rival view does no better: that the first jobs which most women started help most (p = 0.84).

The test is weak. It could reliably find only a change of 6.1 points per step.

### The other planned checks
- **With the chosen controls.** Our plan asked for most checks with and without them. We first ran them without, and the separate check noticed. With the controls picked for all women who had never worked, no reading changes. Without one group of the lot the effect runs from +7.8 to +11.4 (highest p = 0.045), and without office jobs it is +8.4 (p = 0.099). The effect is still clear without upgraded women (+9.0, p = 0.047), in the jobs off the app (+16.3, p = 0.048) and for the ten pairs (+10.2, p = 0.035). It is still not clear on the app (+6.9, p = 0.12) or without the jobs with no children beside her (+5.2, p = 0.21).
- **Order of the five forms.** With fixed hours and no children swapped: +8.8 (p = 0.020). With no children and both limits swapped: +7.7 (p = 0.040). Without the office: +8.2 (p = 0.12), on fewer women.
- **Other meanings of "started".** For jobs on the app: +6.7 (p = 0.13). With at least 10, 50 or 100 tasks done: +5.9, +6.0 and +5.7 (all p > 0.17).
- **App and other jobs apart.** +6.7 on the app (p = 0.13), +15.9 in the other jobs (p = 0.046). The authors report no significant difference between the two for all women.
- **Each pair of jobs with its own effect.** The ten step-down pairs average +10.1 with equal weights (p = 0.035) and +8.5 weighted by women (p = 0.032). The fifteen others average -1.8 and -1.7 (both p > 0.7).
- **Answering the last survey.** Of all women, 92% without a first offer did, and 91% of the others. No first job changed that clearly (all p > 0.12). Among women who had never worked there is no clear difference either (+1.2, p = 0.56).
- **Are the groups alike?** Yes for age, religion, living with in-laws, young children and years of school among women with a step down (all p > 0.2). In the other group, fewer live with in-laws (-8.2 points, p = 0.054) and the women are a year older (p = 0.09).
- **Standard errors made for small groups** (HC3): p = 0.023.

### What we did not test
We did not replicate the results on speed and accuracy at work (Tables IV and V), the machine-learned search for the women who gain most, or the results on well-being, agency and use of talents. We did not rebuild the appendix tables, except those on starting the first job (Table A7) and, in part, on the 25 pairs of jobs (Table A11). The plan that the authors registered is not public, so we do not know if the split by earlier work was planned. Its public page does not name it. An earlier draft from January 2024 gives +6 points for all women (p = 0.032), read through a web tool; the article gives +4 and says that it is not significant. We did not ask the authors about any of this. The jobs lasted a month, and all came from one organisation in one city region.

### What we conclude
The published numbers follow from the published files. Women who had never worked for pay were about 9 points more likely to start a stricter job if they had first been offered a more flexible one. The result survives most of our checks, and it is less certain than one p-value of 0.02 suggests: it is one of two groups, and it leans on one form of second job. Against women with no first offer, the gain seems to come after the yes: we see no clear change in how many agree, and fewer agree and then do not start. But women with another first job also drop away less. So this part is not shown to be special to a flexible first job.

### How this was made
Claude, an AI (artificial intelligence) model, chose the theory and the paper, wrote the code and drafted this page. The identification file and the theory test were locked before any estimate was run, and their checksums were posted in the project's work log at that time. Before the lock we had read the paper, the authors' code and the trial's public page. A second software package reproduced the main results. No person has checked the numbers.

Code: https://github.com/CozyParker/replication-series

### Data sources and licences
- Ho, L., Jalota, S., Karandikar, A. (2026), replication files, Harvard Dataverse. https://doi.org/10.7910/DVN/WWVKAE. Data and text: CC BY 4.0. Code: modified BSD (Berkeley Software Distribution) licence. We changed nothing in the source files. No row on a single woman is published here.
- Bandura, A., Schunk, D. H. (1981), "Cultivating Competence, Self-Efficacy, and Intrinsic Interest Through Proximal Self-Motivation", Journal of Personality and Social Psychology 41(3): 586-598.
