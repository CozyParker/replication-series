# Write-up: r18_grewenig_2025

Drafted by Claude, 30 December 2026.

## Does a social norm change how much girls want to work as mothers? A replication

**Paper:** Grewenig, E., Lergetporer, P., Werner, K., "Gender Norms and Labor-Supply Expectations: Experimental Evidence from Adolescents", forthcoming in the Economic Journal. We compare with the tables of the working paper of 2020, Discussion Paper 259, which we read through a web tool: https://epub.ub.uni-muenchen.de/74220/1/259.pdf. The journal's numbers may differ. We also read the authors' code.

### The idea
Many adults think that mothers of young children should work less. If young people hear this norm, or only think about it, does it change what they want for their own lives?

### Method
2,000 people aged 14 to 17 in Germany answered online in 2019. Chance decided who was in which of four groups:
- **Control:** no word about the norm.
- **Salience:** they guess how many of 100 adults think that mothers, and fathers, of young children should work less.
- **Information:** they are told that 91 of 100 adults think so for mothers, and 41 of 100 for fathers.
- **Both.**

Then everyone imagines being 30 years old with a child aged 1 to 6. The question is how many hours a week they would like to work to earn money, and how many they would like their partner to work. The answers are 0, 10, 20, 30 or 40 hours. The paper calls the answer "expected hours". It is a wish or a plan, and not a forecast. We say "hours they would like to work". "Treated" means any of the last three groups. The "gap" is the father's hours minus the mother's hours.

We built the data again in Python from the raw survey files.

### Result against the paper
Change in hours a week, treated against control:

| | Working paper (2020) | Ours | Control group |
|---|---|---|---|
| **Girls, own hours (headline)** | **-2.610 (0.600)** | **-2.610 (0.600)** | **23.8** |
| Girls, gap in the family | 2.240 (0.766) | 2.240 (0.766) | 7.6 |
| Boys, own hours | -1.814 (0.650) | -1.814 (0.650) | 31.1 |
| Boys, gap in the family | -1.415 (0.980) | -1.415 (0.980) | 10.9 |

Standard errors in brackets. All 126 numbers we checked in Tables 1 to 4 match at the printed digits. The grade is Exact. That word describes the match with the working paper's numbers, not how strong the result is.

**What it means.** Right after they meet the norm, girls want 2.6 hours a week less paid work (interval 1.4 to 3.8). That is 11% of the control group's hours, or 0.29 standard deviations. The gap in the family grows by 2.2 hours (0.7 to 3.7), or 29%. Boys want 1.8 hours less (0.5 to 3.1), or 6%. For boys the gap does not clearly change (-3.3 to +0.5). The smallest changes this design could find are 1.7 hours (girls, own), 2.1 (girls, gap), 1.8 (boys, own) and 2.7 (boys, gap).

We searched once for an earlier replication by another team and found none.

### How sure can we be of the first answer?
**It is strong for girls, and clear for boys.**
- **A new lot.** We drew the groups again 2,000 times. For girls' own hours no draw gave an effect as large. For the girls' gap it is 0.4% of draws, for boys' own hours 0.6%, and for the boys' gap 17%.
- **Other ways to measure.** Without controls the effect for girls is -2.5, and with the survey's weights -2.9. For the girls' gap it is 2.1 and 2.3. For boys' own hours it is -1.9 both times. For the boys' gap it is -1.5 and -1.6, still not clear.
- **Many results.** The authors correct for several tests themselves, with another method (List and others, 2019). We used the Holm correction for the four main results. Then p is 0.0001 (girls, own), 0.011 (girls, gap), 0.011 (boys, own) and 0.15 (boys, gap).
- **People left out.** 63 people in the raw file have no survey weight and are not in the authors' sample. Their share is 4.1% in control, 1.7% in salience, 3.6% in information and 2.7% with both (p = 0.13 for equal shares). With everybody the effect is -2.4 for girls and -1.9 for boys.
- **Alike before.** None of the 13 characteristics differs clearly between treated and control, for all, girls or boys. The closest are schooling (p = 0.09, all) and parents with a university degree (p = 0.07, girls). For all characteristics together our planned test gave p = 0.0000 for girls and 0.88 for boys. The first is a false alarm of the method (see "Small points"). With a corrected test, added later, p is 0.77 (all), 0.50 (girls) and 0.96 (boys). Nobody left the questions on hours open.
- **Fast answers.** Without the fastest tenth it is -2.9 for girls and -1.7 for boys.

**More people choose half-time or less.** Among girls the share with at most 20 hours goes from 59% to 67% (+8 points, p = 0.011). Among boys it goes from 20% to 28% (+8 points, p = 0.015). The share with 30 hours or more falls by the same. A model for ordered answers agrees (-0.52 for girls and -0.42 for boys, both p below 0.01).

| Hours a week | 0 or 10 | 20 | 30 | 40 |
|---|---|---|---|---|
| Girls, control | 10.3% | 49.0% | 29.1% | 11.6% |
| Girls, treated | 19.3% | 47.8% | 26.9% | 6.0% |
| Boys, control | 3.4% | 16.4% | 45.0% | 35.3% |
| Boys, treated | 4.8% | 22.9% | 45.3% | 26.9% |

**It is about young children.** The same question without a child shows no clear change in own hours (girls -0.5, p = 0.38; boys +0.5, p = 0.36) or in the gap (p = 0.46 and 0.54).

**It is about own hours.** The partner's hours do not clearly change (girls -0.4, p = 0.51; boys -0.4, p = 0.63).

### Does it last?
**For all treatments together it fades. For the information it depends on the comparison.** Two to five weeks later 1,319 of the 2,000 answered again. The survey did not repeat the norm before this question. Among these same people:

| Own hours, treated against control | First answer | Weeks later | Change |
|---|---|---|---|
| All | -2.4 (0.5) | -0.5 (0.6), p = 0.39 | +1.9, p = 0.001 |
| Girls | -2.9 (0.8) | -0.9 (0.8), p = 0.25 | +2.0, p = 0.012 |
| Boys | -2.1 (0.7) | -0.3 (0.8), p = 0.71 | +1.8, p = 0.035 |

We added the last column later. For girls the interval weeks later runs from -2.4 to +0.6. So a smaller effect is still possible.

**The authors ask another question, and find that the effect of the information lasts.** They look only at the information, because a reminder is short by its nature. They compare people who got it with the control and salience groups together. Then the effect weeks later is -1.1 for all. We match this too (Table 3). In our own regression, added later, p is 0.026. For girls alone (-1.0) and boys alone (-1.1) it is not clear, as the authors say. Against the control group alone it is -1.0 for all (p = 0.10, added later).

**Does the information effect fade?** In the authors' comparison this is not clear: the change from the first answer is +0.55 for all (p = 0.29), +0.64 for girls (p = 0.35) and +0.44 for boys (p = 0.58). The authors say the same, and we match these numbers. Against the control group alone it does fade: +1.6 for all (p = 0.008) and +1.8 for girls (p = 0.035), but not clearly for boys (+1.2, p = 0.18). We added this after the audit. So the answer depends on the comparison group. One reason is that the salience group gave slightly higher hours than the control group by then (+0.5, not clear, p = 0.53). The authors also show that the effects of all three treatments shrink (Table A8 of the working paper, which we read but did not replicate).

By treatment, weeks later, for all: salience +0.5 (p = 0.53), information -0.6 (p = 0.40), both -1.2 (p = 0.089).

**Who came back?** 63% of the control group and 67% of the treated (difference +3.6 points, p = 0.14). By treatment it is +3.0 points for salience (p = 0.33), +1.1 for information (p = 0.72) and +6.6 for both (p = 0.024).

### Girls and boys, and the three treatments
**The effect on own hours is not shown to differ between girls and boys.** The difference is -0.8 hours (p = 0.37). For the gap in the family it does differ (+3.7, p = 0.003). That follows from the design: when both work less, the gap grows in the girls' families and shrinks in the boys'.

**All three treatments point the same way.** For girls it is -2.0 with salience, -2.6 with information and -3.3 with both. No two treatments differ clearly from each other, for girls or boys. With a strict correction for the twelve results of Table 2, p is 0.061, 0.010 and 0.0001 for girls' own hours. For boys' own hours only both together stays clear (0.022; the others 0.39 and 0.35). For the girls' gap none stays below 0.05 (0.12, 0.26 and 0.061), and none for the boys' gap.

**How people were found.** Among girls who were found through their parents the effect is -4.5 (408 girls), and among the others -1.6 (756 girls, p = 0.017). The difference is 2.8 hours (p = 0.040). The authors also looked at this. They say that the effects are there in both groups, and we see the same. It is one of several such comparisons, and we tested the difference later. For boys it is -1.9 and -1.8.

### Do people who dislike risk follow the norm more?
**Our theory:** breaking a custom has a social price (Akerlof 1980). If that price is a risk, people who dislike risk should move more towards a norm. The step to risk is ours, not Akerlof's or the authors'.

**The verdict of our locked rule is Mixed.**
- Among girls it is clear in our main test. For each standard deviation more love of risk the fall is 1.4 hours smaller (0.65, p = 0.035). Girls below the middle in love of risk cut 3.6 hours, the others 1.8. The difference between these two halves is not clear (p = 0.13, added after the audit).
- Among girls and boys together it is not clear (0.6, p = 0.20). Among boys alone it points the other way (-0.6, p = 0.35).

**We do not put much weight on it.** The design could find only effects of 1.8 or more for girls. We chose one characteristic. When we put each of the other 11 in its place, one more passes 5% (schooling, p = 0.044; added later). Those are 12 tests, and a strict correction would leave none. The effect is seen for hours, but not for the gap (p = 0.38). The full results are in 07_theory.md.

### Small points in the data
- The survey asked about risk after the treatment. The treatment did not clearly change that answer (girls -0.17 on a scale of 0 to 10, p = 0.18).
- Our planned joint test of all characteristics gave p = 0.0000 for girls. Dummies for missing answers that are true for very few people break that test. Without these dummies p is 0.50. We made this change after seeing the first result.
- In the authors' code, school answers written by hand are moved by one step, like the answers with a code. To match their numbers we do the same.

### What we did not test
We did not replicate Table 5 (what people believe about the norm), Table 6 (the second experiment, with a norm for equal roles), Tables A1 to A9, the online tables, or the figures. These numbers are the working paper's; the journal's version has other tables. We did not read the journal's text. The hours are what people aged 14 to 17 would like to work at age 30. They are not work, and not a forecast. We cannot say if their later lives change. People may also answer in the way that the survey seems to want. The authors say that lasting effects speak against this. As the effect of all treatments together is not clear weeks later, this survey alone cannot settle it. The result is for Germany in 2019.

### What we conclude
The numbers of the 2020 working paper are right. When young people meet the norm about mothers' work, girls and boys at once want to work fewer hours at age 30 with a young child, and for girls the gap in the family grows. Weeks later the effect of all treatments together is clearly smaller, and no longer clear. The authors find that the effect of the information lasts and does not clearly shrink, and with their comparison we see the same. Against the control group alone it shrinks. So the survey shows that a norm can move wishes in the moment. How long this lasts is less certain.

### How this was made
Claude, an AI (artificial intelligence) model, chose the theory and the paper, settled the theory after reading the authors' code, wrote the code and drafted this page. The identification file and the theory test were locked before any estimate was run, and their checksums were posted in the project's work log at that time. Before the lock we had read the working paper's tables and the authors' code. A second software package reproduced the main results. No person has checked the numbers.

Code: https://github.com/CozyParker/replication-series

### Data sources and licences
- Grewenig, E., Lergetporer, P., Werner, K., replication package, Zenodo. https://zenodo.org/records/18024108. CC BY 4.0 (Creative Commons Attribution). It holds answers of single people aged 14 to 17. We do not publish them again.
- Akerlof, G. A. (1980), "A Theory of Social Custom, of Which Unemployment May be One Consequence", Quarterly Journal of Economics 94(4): 749-775. We did not read its full text.
