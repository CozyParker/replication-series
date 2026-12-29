# Write-up: r14_somville_2023

Drafted by Claude, 29 December 2026.

## Does a bank account keep food steady when wages are not? A replication

**Paper:** Somville, V., Vandewalle, L. (2023), "Access to banking, savings and consumption smoothing in rural India", Journal of Public Economics 223: 104900. https://doi.org/10.1016/j.jpubeco.2023.104900. Open access, CC BY 4.0 (Creative Commons Attribution).

### The idea
Farm and day labour pays unevenly. A household with no safe place for money may eat well in a good week and poorly in a bad one. The authors offered bank accounts by lot in 17 villages in Chhattisgarh, central India. They find that people saved in them, and that spending on food stopped following the weekly wage. They find no effect on average spending, income, loans or transfers.

### Method
In each village, six women and six men took part. Half of each group, drawn by lot, were offered an account with a bank agent. The authors interviewed the households for up to 17 weeks between February and August 2014: 201 households and 2,685 weekly interviews. They ask how food spending moves with the wage of the same week, inside the same household, and whether that tie is looser for households with the offer.

We wrote our own code and ran it on the authors' published files. The lot decided who was offered an account. It did not decide the wages. So only the difference between the two groups rests on the lot. The authors say that this analysis is their main step away from the plan they registered before they had the data.

### Result against the paper
| All food, tie to the weekly wage | Paper | Ours | 95% interval, ours |
|---|---|---|---|
| Not offered an account | 0.04 (0.01) | 0.039 (0.013) | 0.013 to 0.066 |
| Offered an account | -0.01 (0.01) | -0.013 (0.014) | -0.040 to 0.014 |
| **Difference (headline)** | **-0.05 (0.02)** | **-0.052 (0.019)** | **-0.089 to -0.015** |

Standard errors in brackets. All 62 published numbers that we planned to rebuild match at the two printed decimals, and so do their standard errors: 48 in Table 6, nine on calories in Table 7, three in the corrected Table 9 and two on savings in Table 2. The grade is Exact. It shows that the published numbers follow from the published files.

Amounts are on a scale that works like a logarithm but allows zero (the inverse hyperbolic sine). On that scale, a step from no wage to 150 rupees counts more than twice as much as a step from 150 to 1,500 rupees. For a household without the offer, the first step goes with about 25% more food spending, the second with about 9%.

We searched once for an earlier replication by another team and found none.

### How sure can we be?
**The result holds when we keep the paper's comparison.** We dealt the offer out again 10,000 times on paper, inside each village and among women and men apart. A difference as large as the real one came up 40 times (p = 0.004). It holds when each village has its own weekly ups and downs (-0.050, p = 0.004), and when errors are grouped by the 17 villages (p = 0.026; 0.019 with a method made for few groups). Leaving out any one household or any one village, it stays between -0.062 and -0.039 and is significant each time.

**It does not hold among weeks with a wage.** In 12% of the weeks (321), the household has no wage at all. Without them, the difference is +0.031, with an interval from -0.032 to 0.094 (p = 0.33). It is not significant and has the other sign. If we keep all weeks but mark those without a wage apart, it is +0.029 (p = 0.36). With plain logarithms it is +0.032 (p = 0.25).

**It depends on the scale.** On this scale, results depend on the unit of money. In units of 100 rupees the difference is -0.021 (p = 0.32), in units of 1,000 rupees it is 0.001 (p = 0.97). In plain rupees, with the top 1% cut off, it is +0.002 rupees of food per rupee of wage (p = 0.84).

### What is a week without a wage?
We looked at this after we had seen the results. It was not in our plan, although the plan named the question as a risk.

The paper says that each respondent got 150 rupees in an envelope at the end of each interview. We found no word in the paper or the codebook on whether that money counts as wage. The data suggests that it does:
- In the 2,068 weeks that follow an interview in the week before, the wage is never below 150 rupees. In 1,170 of them it is exactly 150.
- In the 617 other weeks, 321 have no wage at all, and only six show exactly 150. These are first interviews, the first week after the break in May and June, and weeks after a missed interview.

So every week without a wage follows a week without an interview, and so without a payment. The paper itself points the same way. It says that the average household has wage revenue in 87% of the weeks. The wage in the file gives 86.8%. With 150 rupees taken off after each interview, it would be 45%. (The audit of this page found this.)

So we infer that the payment is counted as wage. If this is right, most of the "wage" steps at the bottom of the scale come from the survey, not from work.

We then took 150 rupees off the wage in the weeks after an interview. The difference between the groups becomes -0.011, with an interval from -0.029 to 0.007 (p = 0.23). In new draws of the lot, 2,403 of 10,000 are as large. Food still follows this wage without the offer (0.024, p = 0.001) and with it (0.013, p = 0.014). None of the eight spending groups and none of the three calorie measures shows a clear difference (smallest p = 0.23). The same holds when we take the payment out of total income instead: -0.010 for food (p = 0.23), and no clear difference in any of the eleven (smallest p = 0.19).

With the payment and the earned wage side by side, the difference sits on the payment (-0.206, p = 0.015), not on the earnings (-0.011, p = 0.22). In the offered households, food spending is lower in weeks after a payment than in weeks without one. In the others it hardly differs. Steady food would look different: no change with the payment in the offered group, and a rise in the others. But weeks with and without a payment were not drawn by lot, and they differ in other ways too.

**This does not prove the paper wrong.** Four points speak for it:
- In the weeks that hold no payment, the difference is still there: -0.067, with an interval from -0.119 to -0.015 (p = 0.012; 611 weeks). When the lot is redrawn, p is 0.015 (0.020 in the audit's own code). It is significant without any one household. In a model of all weeks with the payment taken out, it is -0.060 in these weeks (p = 0.006) and about zero in the weeks after an interview; the two differ (p = 0.006). This result is fragile. Without the four weeks in which no food was bought it is -0.034 (p = 0.13), and in units of 100 rupees it is -0.067 with p = 0.19. These weeks are also not typical: they are first interviews, the week after the break, and weeks after a missed interview. One possibility is that 150 rupees a week was itself a buffer, so that the account made a difference only without it. We cannot test that.
- That the payment is in the wage is our inference. The files do not say so. The authors may know better.
- A week without any money coming in is the kind of week in which a savings buffer should matter most. In those weeks, compared with their other weeks, households with the offer spend more on food than the others do (p = 0.002; p = 0.020 without the 22 weeks in which no food was bought). But in only three of the 155 such weeks did an offered household take money out of the account.
- Our corrected test is not sharp. Its interval still includes a difference large enough to undo the whole tie.

### Did the account fill up first?
We added a test of a theory. A buffer has to be filled before it can help (Deaton, 1991). So the tie between wage and food should loosen step by step over the weeks. We found no test of this in the paper. We fixed ours in writing before any estimate.

The accounts filled a little. Among the offered households interviewed in a week, the average balance rose from 65 rupees in the first week to 273 in the last, and the share with any money in the account from 16% to 62%. But the median balance was zero until week 9 and never above 50 rupees. The effect did not grow. Per ten weeks the difference changes by +0.015 (p = 0.37; 0.40 when the lot is redrawn), and the theory predicts a value below zero. It is -0.070 in weeks 1 to 6, -0.085 in weeks 7 to 13 and -0.026 in weeks 21 to 24. Only the first is significant. Total spending (+0.018, p = 0.39) and calories (+0.042, p = 0.32) show no trend either. Leaving out one village at a time, the change stays between 0.006 and 0.022.

The test is weak: it could reliably find only a change of 0.047 per ten weeks, nearly as large as the whole effect. And it uses the wage as recorded, so the question about the payment touches it too. With the payment taken out, the change is -0.001 (p = 0.93), and the smallest change that this version could find is 0.028 (added after the audit).

The theory also says that a new account helps first in good weeks. We see the reverse: in weeks with a wage below the household's own average the difference is -0.088 (p = 0.001), in good weeks it is +0.045 (p = 0.20).

### The other planned checks
- **Eight spending groups at once.** Three of the eight show a significant difference: perishable food, all food and frequent spending. All three also pass the strict Holm correction (p = 0.036, 0.040 and 0.046).
- **Calories and savings.** The numbers of the paper match. Offered households saved more in the account and, more weakly, in all liquid savings (0.48, p = 0.013).
- **Total income in place of the wage** (Table 6, Panel B of the paper): the difference for food is -0.046 (p = 0.021), as published.
- **The authors' other measure.** They compare weeks below and above the household's own median wage. The offered households' food falls less in low weeks (difference 0.216, p = 0.009). With total income it is 0.151 (p = 0.038). Both use the wage or income as recorded.
- **Are the groups alike?** Yes. Mean wage, share of weeks without a wage, ups and downs of the wage, and number of interviews do not differ clearly (all p > 0.10).
- **Missed interviews.** The link between this week's wage and missing the next interview does not differ clearly between the groups (p = 0.10).
- **This week and last week together.** The sum of the two differences is +0.030 (p = 0.45). This check can use only weeks that follow an interview, so it leaves out all weeks without a wage.
- **Women and men.** -0.065 for women (p = 0.037), -0.039 for men (p = 0.078). A description only; we did not test whether they differ.

### Other looks added after the results
Without the 22 weeks in which no food was bought, the headline is -0.025 (p = 0.063). Without first interviews it is -0.045 (p = 0.027). In weeks after an interview it is +0.039 (p = 0.28). In weeks with a wage above 150 rupees it is +0.106 (p = 0.034), in weeks with 0 or 150 rupees only -0.072 (p = 0.006). The logarithm of the amount plus one gives -0.051 (p = 0.007); the authors report this test themselves, in Table B12 of their appendix. In weeks with a wage, calories, total spending and perishable food show no difference (all p > 0.45), and neither does money moving into the account (p = 0.21; 0.07 with the payment taken out).

### What we did not test
We did not replicate Tables 1, 3 to 5 and 8, Panels A and B of Table 2 and the other columns of its Panel C, Panels A and C of Table 7, columns 2 to 6 of Table 9 Panel A and all of its Panel B, or the appendix tables. We read the paper through a web tool that summarises, and we did not read its appendix, so the authors may discuss some of these points there. We did not ask the authors about the payment. The study covers 17 villages over half a year. Spending on food is not the same as food eaten.

### What we conclude
All the numbers we checked replicate exactly. Most offered households used the accounts, and the balances stayed small. The finding that food stopped following the wage is less certain than it looks, because the recorded wage seems to hold the survey's own payment. With the payment taken out, there is no clear sign of steadier food over all weeks. In the weeks that hold no payment there is one, and it is fragile. None of this shows that accounts do not help.

### How this was made
Claude, an AI (artificial intelligence) model, chose the theory and the paper, wrote the code and drafted this page. The identification file and the theory test were locked before any estimate was run, and their checksums were posted in the project's work log at that time. Before the lock we had read the paper through a web tool, the authors' code and codebook, and seen how the wages are distributed. A second software package reproduced the main results. A separate AI audit recomputed the results with its own code and found the payment in the wage on its own. It first failed this page on seven points of reporting, which were then corrected. No person has checked the numbers.

Code: https://github.com/CozyParker/replication-series

### Data sources and licences
- Somville, V., Vandewalle, L. (2023), replication files, Harvard Dataverse. https://doi.org/10.7910/DVN/OQA5AL. Licence: CC0 1.0 (Creative Commons Zero, no rights reserved). We changed nothing in the files.
- Deaton, A. (1991), "Saving and Liquidity Constraints", Econometrica 59(5): 1221-1248.
