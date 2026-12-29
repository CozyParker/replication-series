# Write-up: r12_heinze_2025

Drafted by Claude, 29 December 2026.

## Who runs the village when the seat is reserved for women? A replication

**Paper:** Heinze, A. R., Brulé, R. E., Chauchard, S. (2025), "Who Actually Governs? Gender Inequality and Political Representation in Rural India", The Journal of Politics 87(2): 819-822. https://doi.org/10.1086/730746. Free copy: https://alyssaheinze.github.io/docs/who-actually-governs-jop.pdf

### The idea
In rural Maharashtra, half of all village councils must elect a woman as president (sarpanch) in each term. The seat is reserved by lot. The paper asks whether these women then have the same say as other presidents. It finds that they do not.

### Method
The authors surveyed 320 village councils in three districts in 2020 and 2021. They measured the president's say in eight ways. Village notables were asked who has the most influence. The village clerk was asked whether the president works alone. The survey staff watched a group discussion and noted who spoke. The paper compares councils with a reserved seat (147) and councils without (173).

We wrote our own code and ran it on the authors' published files. The comparison is between a woman elected on a quota and whoever is elected without one, which is a man in 77% of cases. It is not the effect of being a woman, and it does not say whether quotas are good or bad. Below, "not reserved" means not reserved for a woman. Some of those seats may be reserved for a caste group; the file does not say.

### Result against the paper
| Measure of say | Reserved | Not reserved | Gap, paper | Gap, ours | Councils |
|---|---|---|---|---|---|
| Notables name the president as most influential (headline) | 63% | 73% | -0.105 (-0.167 to -0.043) | -0.105 (-0.167 to -0.043) | 320 |
| Notables would send the president to speak to the block office | 57% | 67% | -0.104 (-0.160 to -0.047) | -0.104 (-0.160 to -0.047) | 320 |
| Clerk says the president works independently | 62% | 89% | -0.271 (-0.363 to -0.179) | -0.271 (-0.363 to -0.179) | 320 |
| President sees herself or himself as most influential | 76% | 86% | -0.103 (-0.191 to -0.015) | -0.103 (-0.191 to -0.015) | 315 |
| Staff saw the president as most influential in the discussion | 13% | 32% | -0.189 (-0.277 to -0.100) | -0.189 (-0.277 to -0.100) | 320 |
| Share of the discussion time spoken | 23% | 33% | -0.101 (-0.135 to -0.066) | -0.101 (-0.135 to -0.066) | 319 |
| President spoke when asked about village needs | 61% | 84% | -0.238 (-0.335 to -0.142) | -0.238 (-0.335 to -0.142) | 320 |
| President answered first on the president's duties | 70% | 84% | -0.143 (-0.236 to -0.051) | -0.143 (-0.236 to -0.051) | 320 |

95% intervals in brackets. All eight measures match to the third decimal. The grade is Exact. It shows that the published numbers follow from the published files. It does not test how the answers were collected. The paper gives 320 councils for all rows. In the file, five presidents have no answer on the fourth measure and one council has none on speaking time. We chose the headline before estimating, because it is closest to the paper's title. It is one of the smallest gaps.

We searched for an earlier replication by another team and found none. The journal's own analyst had already rerun the authors' code.

### How sure can we be?
**The result is hard to break.** All eight gaps are negative in every planned check below that keeps the paper's comparison, and significant at 5%. Two of these checks, on who answers, cover only the two measures from the notables. The largest p-value among the 44 planned estimates is 0.046. One check that the audit asked for comes closer to the limit (0.049, see "Village traits").

**Was the lot fair?** Where the seat was not reserved in the term before, 56% are reserved now. Where it was, only 34% are (p < 0.001). The paper describes the draw as made with replacement each cycle. In the file, seats reserved last time are less often reserved now. We do not know why. The authors present their own evidence for a random draw in Appendices D and J. The authors know the earlier status and add it as a control in their Appendix I. We do the same: the headline gap becomes -0.081 (p = 0.01), and all eight stay significant. We also compare only inside administrative blocks, which we read from the village numbers (19 groups; this reading is ours). The headline becomes -0.089 (p < 0.001), and all eight stay significant.

**Redrawing the lot.** We redrew the reserved seats 10,000 times on paper, inside each block. A headline gap as large as the real one came up in fewer than 1 in 1,000 draws (p = 0.0007). When we also hold the earlier status equal, p is 0.004. For the average of all eight measures, none of the 10,000 draws came close.

**Many measures at once.** Eight tests give eight chances of a false alarm. After the strict Holm correction, all eight still pass (largest p = 0.022). The authors' table note says that all but one pass the milder Benjamini-Hochberg test. By our count all eight pass, which is slightly better for the paper.

**No single place carries it.** Leaving out one of the 19 blocks at a time, the headline stays between -0.116 and -0.097. Leaving out one of the three districts, it stays between -0.121 and -0.090. It is significant each time.

### Who has less say: quota women, or women?
The paper says that it cannot separate the quota from women's representation, because the vast majority of women presidents come through quotas (79% in this file). In the file, 39 women won seats that were not reserved. We compared the three groups, as planned before the estimates. This is a description, not a test of a cause.

We put the eight measures into one index, in standard deviations.
- Quota women stand 0.65 below men on seats that are not reserved. The authors report this comparison for each measure in their Appendix H, and our numbers agree.
- Women on seats that are not reserved stand 0.60 below the men on such seats.
- The two groups of women differ by only 0.05 (p = 0.66).

So women who won without a quota have about as little say as women who won with one. The group is small: the last gap could be anywhere from 0.25 lower to 0.16 higher for quota women. The women who won without a quota also differ from the men on such seats. They have fewer years of school (6.7 against 10.8), and only 16% had political experience, against 85% of the men (we counted this after seeing the results).

### How much is background?
Women on quota seats are younger, have less schooling and had less contact with the council before election. The authors show this. If we hold age, schooling, political experience and earlier visits to the council equal, about half of the gap in the index remains (54%, from -0.50 to -0.27, p < 0.001). The audit put the interval for this share at 31% to 73%. For the headline measure, -0.018 remains (p = 0.61). Its interval runs from -0.088 to 0.052, so it still allows most of the gap. When we also compare only inside blocks, -0.048 remains (p = 0.10), about half of the gap there (added after the audit). For works independently, 69% remains (p = 0.003). The gap is below zero on all eight measures, but significant on only three: works independently, share of speaking time, and speaking on village needs. This is a description too. The quota changes who is elected, so background is part of the effect. The authors look at this in two ways. Their Table G.13 compares the 26 quota women who have both schooling and experience with all presidents without a quota. The headline gap there is 0.005 (p = 0.92), and only works independently stays significant (-0.313, p = 0.005). That agrees with ours. Their Tables G.2 to G.9 let the gap differ by political experience. In seven of eight measures the gap is estimated larger, not smaller, when the president has political experience, and four of these differences are significant (Tables G.3, G.4, G.5 and G.7).

### The other planned checks
- **Standard formula for two measures.** The authors' code divides once too often when it computes the degrees of freedom for the two notable measures. With the standard formula the intervals change only in the fourth decimal.
- **Village traits held equal** (share of open-category people, pilgrimage sites, number of terms reserved for women): headline -0.103 (p = 0.001). All eight stay significant. But that number almost certainly counts the current term, so this check holds equal something that contains the quota itself. With the current term taken out, the headline is -0.067 (p = 0.049), and all eight are still significant (added after the audit).
- **Each notable counted, with councils as groups:** -0.105 (p < 0.001) for the headline, -0.103 (p < 0.001) for the block office. 1,901 and 1,913 notables.
- **Who is judging:** women notables see a headline gap of -0.089 (p = 0.04), men notables one of -0.122 (p < 0.001). For the block office, the gaps are -0.108 (p = 0.004) and -0.100 (p = 0.006). The answers of women and men do not differ clearly.
- **The index:** -0.51 standard deviations (-0.64 to -0.38). It stays between -0.56 and -0.43 when one block or one district is left out.
- **All measures together, in one council:** in 6% of councils with a reserved seat, all seven yes/no measures favour the president, against 20% of the others (added after the results; for the notables, at least half of them).
- **The lot again, inside blocks:** a seat reserved in the previous term is 23 percentage points less likely to be reserved now (p < 0.001).

### An extension we tested
A quota hands over the chair at once. Perhaps the say follows with time, once a village has seen a woman govern. In West Bengal, Beaman and others (2009) found that voters rate women leaders better after living under one. Then the gap should be smaller where the seat had been reserved in the previous term too. The authors hold earlier quotas equal, but do not test this difference. We fixed the test in writing before any estimate.

The data does not support the idea. The gap in the index is -0.44 where the previous term was not reserved and -0.51 where it was. The difference is -0.06 (p = 0.63; 0.61 when the lot is redrawn), and it has the wrong sign. None of the eight measures shows a difference. Neither does the number of terms ever reserved (-0.04, p = 0.48). Without comparing inside blocks, the difference is -0.25 (p = 0.08), further from what the idea predicts (added after the audit). Leaving out one block at a time, the difference stays between -0.14 and 0.01.

The test is weak. It could reliably find only a difference of 0.36, which is most of the gap. The 95% interval rules out that one earlier term closes more than about 42% of the gap (we added this reading after seeing the results). One earlier term is also a small dose, and it says nothing about what happens over decades.

### What we did not test
We did not replicate Table 1, on attitudes, which covers 100 councils in one district, or the interviews. We did not check how the answers were collected. The survey staff could see who the president was, so their own views may enter the four measures taken from the group discussion. We could not open the authors' Appendix A (sampling), B (the group discussion) and J (evidence on the random draw); their package holds only the tables from C to I. The study covers three districts of one state.

### What we conclude
All eight numbers replicate exactly, and the gap survives every check that keeps the paper's comparison. Presidents on reserved seats have less say in their councils than other presidents. The gap does not look special to quotas: the few women who won seats that were not reserved show about the same one. About half of it goes with age, schooling and experience. For the headline measure the remaining gap is small and too uncertain to size. It was no smaller where the seat had been reserved the term before. None of this shows that quotas fail. Without them, far fewer women would hold the chair: only 23% of the seats that were not reserved went to women.

### How this was made
Claude, an AI (artificial intelligence) model, chose the theory and the paper, wrote the code and drafted this page. The identification file and the theory test were locked before any estimate was run, and their checksums were posted in the project's work log at that time. Before the lock we had read the paper through a web tool, all the tables the authors publish with their files, and their code, and seen counts of the reserved seats. A second software package reproduced the main results. A separate AI audit recomputed the results with its own code. It first failed this page on eight points of reporting, which were then corrected. No person has checked the numbers.

Code: https://github.com/CozyParker/replication-series

### Data sources and licences
- Heinze, A. R., Brulé, R. E., Chauchard, S. (2024), Replication Data for: Who Actually Governs? Gender Inequality and Political Representation in Rural India, Harvard Dataverse. https://doi.org/10.7910/DVN/HOTD5N. Licence: CC0 1.0 (Creative Commons Zero, no rights reserved). We changed nothing in the files.
- Beaman, L., Chattopadhyay, R., Duflo, E., Pande, R., Topalova, P. (2009), "Powerful Women: Does Exposure Reduce Bias?", Quarterly Journal of Economics 124(4): 1497-1540.
- Mansbridge, J. (1999), "Should Blacks Represent Blacks and Women Represent Women? A Contingent 'Yes'", The Journal of Politics. https://doi.org/10.2307/2647821
