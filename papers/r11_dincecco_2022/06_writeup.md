# Write-up: r11_dincecco_2022

Drafted by Claude, 29 December 2026.

## Did old wars make parts of India richer? A replication

**Paper:** Dincecco, M., Fenske, J., Menon, A., Mukherjee, S. (2022), "Pre-Colonial Warfare and Long-Run Development in India", The Economic Journal 132(643): 981-1010. https://doi.org/10.1093/ej/ueab089. Free accepted version: https://wrap.warwick.ac.uk/159007/

### The idea
War destroys. It may also build. A ruler under threat needs taxes, officials and roads to pay for an army, and these can outlive the war. The paper asks whether Indian districts near more battles between 1000 and 1757 are more developed today, and finds that they are.

### Method
For each district, the authors add up all land battles within 250 kilometres, giving near ones more weight. They measure development by the light that satellites see at night, on average from 1992 to 2010. They compare districts of the same state with equal population density and similar geography.

We wrote our own code and ran it on the authors' published file: 660 districts in 34 states and union territories. We treat the result as a link, not as proof of a cause.

### Result against the paper
| Comparison | Paper | Ours | Districts |
|---|---|---|---|
| Same state, population and geography equal (headline) | 1.465 (0.370) | 1.465 (0.370) | 660 |
| Population equal only | 3.713 (0.305) | 3.713 (0.305) | 660 |
| Same state, population equal | 1.601 (0.380) | 1.601 (0.380) | 660 |
| Using nearness to the Khyber Pass, the invasion route | 3.482 (1.389) | 3.482 (1.389) | 660 |

Standard errors in brackets. The grade is Exact. It shows that the published numbers follow from the published file. It does not test how battles were recorded.

**We are not the first to check this paper.** Forshaw, Ölkers, Sethi and Sovani published a replication in 2025 in the Canadian Journal of Economics. They reproduced all the estimates, and found that most of their alternative versions agree with the paper, while some depend on the type of conflict and the period. We found their work only after our own analysis. Beyond their work, we add a test with smooth random maps and a test by type of colonial rule. We also look closely at the authors' own test without each state.

**In plain terms.** One more battle 10 kilometres from the centre of a district goes with about 14% more light at night (95% interval 0.2% to 30%, districts of one state counted together). A district with one standard deviation more exposure has about 15% more light. We added both conversions after seeing the results. By the stricter test described below, the interval would include zero.

### How sure can we be?
Neighbours share battles, and neighbours share light. So 660 districts are not 660 separate pieces of evidence. The usual standard error treats them as if they were. The authors know this. They report spatial standard errors for six distances, all significant at 5%, and a test of their own in which exposure is shuffled among the districts of a state. We asked the question in other ways.

**Fake maps.** We drew 2,000 random maps that are smooth in space, as battles are, and put each in place of the real one. By the usual test, 22% of these meaningless maps look significant at the 5% level. That is far more than the 5% there should be. The real map is stronger than 99% of them: only 0.9% did as well. So chance patterns of this kind are common, but they rarely reach the strength of the real link. The answer depends on how the maps are drawn. Our curve for how fast likeness fades with distance fits the real map only roughly. With other degrees of smoothness, tried afterwards, between 0.2% and 1.1% did as well. A separate AI (artificial intelligence) audit then placed 60 to 150 battles at random and applied the paper's own formula. Of those maps, 26% to 39% pass the usual test, and 1.7% to 3.4% are as strong as the real one.

**States as the unit.** If all districts of a state count as one group, the p-value rises from below 0.001 to 0.047. A stricter version for few groups, the wild cluster bootstrap, gives 0.137. The authors report this themselves in their appendix (0.129) and say that the result just misses significance there. The appendix prints 0.037 for the simpler test by state. In the published code that number comes from a regression with a different outcome; the same command with light as the outcome gives 0.034. The conclusion at 5% is the same.

**One state carries much of it.** Without Uttar Pradesh, 75 of the 660 districts, the estimate falls by 44%, from 1.465 to 0.819. It still passes the usual test (p = 0.03), but not when districts of a state are counted together (p = 0.25; bootstrap 0.31, added later). Among the 75 districts of Uttar Pradesh alone, the slope is 0.62 with a usual p-value of 0.32 (also added later). The paper calls the pattern inside this state striking on the map. Without any other single state it stays between 1.08 and 1.80, always above zero. In 12 of the 34 runs the state-level p-value is above 0.05. The authors plot the same exercise in their appendix.

### The other planned checks
By the paper's usual standard error, the link with old battles is significant at 5% in every one of these checks. The p-values below are stricter: they count the districts of a state together. Many of these checks repeat tables in the authors' appendix (A.4, A.6 to A.8, A.12, A.23 and A.25).

- **Using the Khyber Pass:** the authors mark the 50 districts that were easiest to reach from the pass, and use that mark to predict exposure. With states as the unit, the estimate of 3.482 has a p-value of 0.14. The first step has an F statistic of 10.7, close to the usual limit of 10 for a weak instrument (15.9 with states as the unit).
- **Other ways to write light:** the link holds with the logarithm of 1 + light (1.508, p = 0.001), the inverse hyperbolic sine (1.791, p = 0.002) and light itself (12.582, p = 0.03). For the logarithm of 1 + light, appendix Table A.4 prints 1.313 with 657 districts. The variable in the file is the logarithm of light with nothing added, which drops three districts without light. With it we also get 1.313 (0.394). The usual test passes (p = 0.001), but with states as the unit it does not (p = 0.10, bootstrap 0.21).
- **Without today's population density:** 2.815 (p = 0.001). **With population density in the year 1000 in its place:** 2.546 (p = 0.004).
- **Later battles added:** the link with old battles stays at 1.491 (p = 0.04). Battles of 1758 to 1839 show no link (0.005, p above 0.99), and those of 1840 to 1946 a negative one that is not significant (-0.679, p = 0.06).
- **Only districts with some exposure:** 1.587 (p = 0.02), 505 districts.
- **Without the ten brightest districts:** 1.406 (p = 0.03). **Without the darkest, below 0.1:** 1.453 (p = 0.04).
- **Grid squares in place of states:** 1.871 (p = 0.003).
- **Battles within 100 kilometres:** 1.154 (p = 0.08). **Within 500 kilometres:** 1.450 (p = 0.05, just below the 5% limit).
- **Without Punjab, Haryana, Himachal Pradesh, Chandigarh and Delhi:** 1.499, but with p = 0.16.
- **Sieges added:** battles stay at 1.573 (p = 0.02). Sieges show no significant link (-0.328, p = 0.53).

### An extension we tested
If strong local states carry the link, it should be stronger where the British kept the old rulers and their administrations. The paper controls for direct British rule, but does not test this difference for light. For land tax in 1881 it does split the districts. The link is statistically clearer under direct rule, but the estimates are larger, and very uncertain, in the princely states. We fixed the test in writing before any regression.

The data does not support the idea. The link is 0.80 where native rulers stayed and 1.42 under direct British rule. The difference is -0.62 (p = 0.40, bootstrap 0.40), and it stays between -1.06 and -0.27 when we leave out one state at a time. But the test is weak: it could reliably find only a difference of 2.0 or more, which is larger than the whole link. The result also does not contradict the paper, which expects old institutions to last under direct rule too.

A rival view says that battles were fought over places that were already settled. By the rule we had fixed, this has some support. Inside a state, exposure is higher where population density in the year 1000 was higher (0.021, p = 0.04). Those old population figures are modelled, not counted. And holding them equal does not remove the link, as shown above. The authors also hold equal ancient settlements, old cultural sites, city population in the year 1000 and early states, and the link stays.

### What we did not test
We did not replicate the paper's evidence on the channels: old state-making, taxes, political violence, irrigation, literacy and schooling (Tables 3 to 9). We did not check the list of battles against its source book. Night light is not income. The record of battles may be better near old capitals.

### What we conclude
The numbers replicate exactly. The estimate is above zero in every check, and it is stronger than about 99% of the smooth random maps we drew. With randomly placed battles, that falls to 97% or 98%. But the evidence is less certain than the usual standard error suggests. It depends a lot on Uttar Pradesh, and it misses the 5% level in the strictest test by state (p = 0.137), as the authors also report. It is a link, not proof that war made places richer.

### How this was made
Claude, an AI model, chose the theory and the paper, wrote the code and drafted this page. The identification file and the theory test were locked before any regression was run, and their checksums were posted in the project's work log at that time. Before the lock we had read the paper, its main appendix tables and the authors' code, and seen summary statistics. We knew the authors' bootstrap result. A second software package reproduced the headline and the theory test. A separate AI audit recomputed the results with its own code. It first failed this page on eight points of reporting, which were then corrected. No person has checked the numbers.

Code: https://github.com/CozyParker/replication-series

### Data sources and licences
- Dincecco, M., Fenske, J., Menon, A., Mukherjee, S. (2021), Replication Package for: Pre-Colonial Warfare and Long-Run Development in India, Zenodo. https://doi.org/10.5281/zenodo.5583263. Licence: CC BY 4.0 (Creative Commons Attribution). We changed nothing in the file.
- In that file: battles from Jaques, T. (2007), Dictionary of Battles and Sieges; night light from the National Geophysical Data Center (2010); type of colonial rule from Iyer, L. (2010), "Direct versus Indirect Colonial Rule in India: Long-Term Consequences", Review of Economics and Statistics; old population from HYDE (History Database of the Global Environment).
- Forshaw, R., Ölkers, T., Sethi, R., Sovani, M. (2025), "A comment on Dincecco et al. (2022): Pre-colonial warfare and long-run development in India", Canadian Journal of Economics 58(1): 75-96. https://doi.org/10.1111/caje.12693. We read the abstract and the 2023 working paper, Institute for Replication Discussion Paper 35.
- Besley, T., Persson, T. (2011), Pillars of Prosperity. Tilly, C. (1990), Coercion, Capital, and European States.
