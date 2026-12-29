# Write-up: r09_becker_2025

Drafted by Claude, 29 December 2026.

## Do people whose ancestors herded animals hold stricter views on women? A replication

**Paper:** Becker, A. (2025), "On the Economic Origins of Concerns over Women's Chastity", Review of Economic Studies 92(4): 2303-2329. https://restud.com/wp-content/uploads/2024/08/Main.pdf

### The paper's theory
Herding took men away from home, often for long periods. They could not see what their wives did, so herding societies had more reason to adopt rules that limit women's sexual behaviour and movement. The paper argues that these rules outlived herding. People whose ancestors herded more still hold stricter norms, even when compared only with others in their own country.

### Method
The World Values Survey asks people how far abortion can be justified. The paper matches each person, by the language spoken at home, to a historical record of how that group once lived. It then compares people within the same country. This shows an association. It shows a cause only if groups with more herding in their past do not differ in other old ways that matter.

We wrote our own code and ran it on the author's published files: 205,201 people, 138 languages.

### Result against the paper
| Link with one standard deviation more ancestral herding | Paper | Ours |
|---|---|---|
| Disapproval of abortion (headline) | 0.049 (0.011) | 0.049 (0.011) |
| Same, with age, sex and survey year | 0.046 (0.008) | 0.046 (0.008) |
| Same, with the year of the historical record | 0.041 (0.008) | 0.041 (0.008) |
| Same, with religion, education, city and family controls | 0.036 (0.012) | 0.036 (0.012) |
| Past societies: wife moves to the husband's family | 0.095 (0.014) | 0.095 (0.014) |
| Past societies: insistence on virginity | 0.052 (0.025) | 0.052 (0.025) |

Standard errors in brackets. The first four rows are in standard deviations of disapproval. The last two are changes in a yes or no outcome, comparing societies on the same continent. Without that restriction they are 0.211 and 0.061, as published. The grade is Exact. It shows that the published numbers follow from the published files. It does not test how those files were built.

In plain terms: one standard deviation more herding goes with 2.4 more people in every 100 giving the strictest answer, that abortion is never justifiable (95% interval 1.6 to 3.2). Overall, 45 in 100 give that answer.

### Where the comparison comes from
Comparing people within a country works only where a country has language groups with different herding pasts. In 27 of the 96 countries everyone in the data has the same score. The other 69 countries hold 84% of the people. Among them, two countries hold most of the difference:

| Country | People | Share of the variation in herding that the comparison uses |
|---|---|---|
| South Africa | 12,013 | 58% |
| Kazakhstan | 2,519 | 19% |
| Ethiopia | 1,811 | 5% |
| The other 93 countries | 188,858 | 18% |

- **Without South Africa** the estimate is 0.028 and no longer significant at the 5% level (p = 0.055 by the usual method, 0.30 by the stricter one described below). It is the only country whose removal does this. Without any other single country it stays between 0.047 and 0.053.
- **Without South Africa and Kazakhstan** it is 0.018 (95% interval -0.027 to 0.062).

In South Africa the highest herding score belongs to people who speak Afrikaans at home. The historical record for that language is the Boers, settlers of European descent, as described around 1850. Afrikaans speakers have the same score as Kazakh speakers, 4.7 standard deviations above the average person in the survey. So part of the headline compares Afrikaans speakers with speakers of African languages and English. These groups differ in much more than herding. Many people who speak Afrikaans at home today are also not descended only from the Boers. This is our reading. We have not asked the author.

The link does not depend only on that contrast. Within South Africa, among speakers of the eight African languages alone, it has the same sign and is larger: 0.229, on too few languages for a reliable p-value. With Afrikaans and English speakers in South Africa dropped and everyone else kept, the estimate is 0.040 (p = 0.004 by the usual method, 0.08 by the stricter one).

We added the estimate without both countries, those in the paragraph above, and the stricter p-values without South Africa and without Afrikaans after seeing the results. The full set of later looks is in `after_the_lock.csv` in the code repository.

Leaving out one language at a time, the estimate runs from 0.034 (without Afrikaans, p = 0.03) to 0.057 (without English). It is significant every time by the usual method. By the stricter one, p is 0.052 with every language and 0.18 without Afrikaans.

### The other planned checks
- **A stricter p-value.** The usual method can be too confident when a few groups carry the result. A wild cluster bootstrap, made for this problem, gives p = 0.052. The usual method gives p below 0.001.
- **Clusters by language and by country together:** p below 0.001, 95% interval 0.025 to 0.073.
- **Every country counted equally:** 0.061 (0.023), p = 0.009. It stays at 0.060 (p = 0.03) without South Africa. This version also rests on few countries: five supply 71% of it. The audit added these last figures after the results.
- **The paper's test for cause.** It uses how suitable the ancestors' land was for herding. On that smaller sample of 167,073 people the ordinary estimate is 0.057, as published. The test gives 0.140, as published, with a standard error of 0.116, so it cannot settle the matter. The paper prints 0.115. The difference is a small-sample factor that the author's software leaves out by default; without it we also get 0.115. Land suitability barely predicts herding in this sample (first-stage F of 1.0, where 10 is the usual minimum). The paper itself does not rely on it for abortion.
- **Historical use of the plough** has no clear link with these views (0.013, p = 0.70), and adding it leaves the herding estimate at 0.048, as published.
- **India alone:** -0.041, with a 95% interval from -0.252 to 0.169 (3,352 people, 14 languages). The data cannot say whether the link holds within India.
- **Past societies without one continent at a time:** the link with moving to the husband's family stays between 0.079 and 0.123, and is significant every time. This is the sturdiest result here.
- **Insistence on virginity, the same check, added after the results at the audit's request:** the link falls from 0.052 to 0.025 (p = 0.35) without the societies of temperate Asia, and to 0.048 (p = 0.07) without those of tropical Asia.

### An extension we tested
We asked whether the link fades where life has moved furthest from herding. We fixed the test in writing before any estimate. The data does not support it. We found no sign that the link is weaker in cities (difference +0.021, 95% interval -0.031 to 0.073, p = 0.42). The version comparing within city and village groups of each country gives +0.006 (p = 0.63). We also found no sign that it is stronger among older people (p = 0.66). Leaving out one country at a time does not change this. The test could reliably detect only a difference of 0.073 or more, which is larger than the link itself outside cities, so a moderate fading remains possible.

### What we did not test
The paper also reports links with infibulation (a severe form of genital cutting), freedom of movement, cheating and the number of partners. Those use the Demographic and Health Surveys. We did not use that file, because its terms limit sharing. We also did not test the paper's result on how folktales portray women, its spatial and language-family standard errors, or its checks on other explanations apart from the plough: economic development, other kinds of animal husbandry and other forms of cutting. Our result says nothing about any of these.

### What we conclude
The headline replicates exactly. Its support within countries is narrow: most of it comes from South Africa and Kazakhstan, and a stricter test puts it at the edge of significance. We would not quote it as a pattern seen across the world's countries. Among past societies, the link with moving to the husband's family holds up well. The link with insistence on virginity does not hold without the societies of temperate Asia.

### How this was made
Claude, an AI (artificial intelligence) model, chose the theory and the paper, wrote the code and drafted this page. The identification file and the theory test were locked, with a time stamp, before any estimate was run. We had read the author's code before writing ours. A second software package reproduced the headline, the estimate without South Africa and the main theory test. A separate AI audit recomputed the main results with its own code. It first failed this page on five points of wording and disclosure, which were then corrected. No person has checked the numbers.

Code: https://github.com/CozyParker/replication-series

### Data sources and licences
- Becker, A. (2024), replication package, Zenodo. https://zenodo.org/records/11491850. Licence: CC BY 4.0 (Creative Commons Attribution). Not republished here.
- World Values Survey: Inglehart, R. and others (eds) (2014), World Values Survey: All Rounds, Country-Pooled Datafile Version. Madrid: JD Systems Institute. https://www.worldvaluessurvey.org/WVSDocumentationWVL.jsp
- Ethnographic Atlas: Murdock, G. P. (1967), Ethnographic Atlas, University of Pittsburgh Press, through D-PLACE (Database of Places, Language, Culture and Environment): Kirby, K. R. and others (2016), "D-PLACE: A Global Database of Cultural, Linguistic and Environmental Diversity", PLoS One 11: e0158391.
