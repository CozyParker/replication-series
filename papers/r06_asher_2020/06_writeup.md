# Write-up: r06_asher_2020

Drafted by Claude for Varun Singoor, 2026-12-29.

## Do new village roads move workers out of farming? A replication

**Paper:** Asher, S. and P. Novosad (2020), "Rural Roads and Local Economic Development", American Economic Review 110(3): 797-823. https://doi.org/10.1257/aer.20180268

### The paper's theory
A village without a paved road is cut off from outside jobs and markets. A road lowers the cost of reaching them, so workers may leave farming and incomes may rise. The paper finds the first and little sign of the second: workers leave agriculture, while farm output, assets and consumption barely change.

### Method
India's rural road programme, PMGSY (Pradhan Mantri Gram Sadak Yojana), gave priority to villages above 500 or 1,000 people. Villages just above and just below the line are otherwise alike, so the jump in road building at the line shows what a road does. This is a fuzzy RD (Regression Discontinuity).

We wrote our own code and ran it on the data file the authors published: 11,432 villages in six states. Villages above the line were 21 percentage points more likely to get a road by 2012.

### Result against the paper
| Effect of a new road | Paper | Ours |
|---|---|---|
| Share of workers in agriculture | -0.092 (0.043) | -0.092 (0.043) |
| Share of workers in manual labour | 0.072 (0.043) | 0.072 (0.043) |
| Households living mainly on farm income | -0.030 (0.044) | -0.030 (0.044) |
| Households living mainly on manual labour | -0.011 (0.044) | -0.011 (0.044) |
| Villages | 11,432 | 11,432 |

Standard errors in brackets. The grade is Exact. This shows that the published numbers follow from the published data. It does not test how that data was built. Ananya Joshi reported the same match earlier, in R: https://github.com/ananyadesign24/rural-roads-replication

### Does the Census agree?
The paper's farm-work share comes from the SECC (Socioeconomic and Caste Census) of 2012. The Population Census of 2011 also counts farm workers. We put its figures on the same villages, with the same roads and the same method.

| Source | Effect on the farm-work share | 95% interval |
|---|---|---|
| SECC 2012, the paper's measure | -9.2 percentage points | -17.6 to -0.7 |
| Census 2011, all workers | -1.2 percentage points | -7.2 to 4.9 |
| Census 2011, main workers only | -2.5 percentage points | -9.9 to 4.9 |

The Census does not confirm the fall. It does not refute it: the gap between the first two rows is 8.0 points with a p-value of 0.09, so the two could still be the same effect. The Census range alone leaves out 9.2, but the test of the gap is the correct comparison.

### Why the two sources may differ
They classify hired farm workers differently. Below the line, the shares of workers are:

| Work | SECC file | Census 2011 |
|---|---|---|
| Cultivators (in the SECC file, skilled farm workers) | 43% | 43% |
| Hired farm work | 5% | 41% |
| Manual labour, labelled as not farming | 45% | not a Census category |

The cultivator shares agree. Census cultivators include tenants, so this is not only people who own their land. Hired farm work nearly disappears in the SECC file. The likely reason is that many people recorded only as "labourer" there work on farms. This is our inference. We have not asked the authors, who note that the SECC does not report manual labour in more detail (footnote 16). They point to a national survey of 2011-12, in which construction is the most common sector for manual work outside farming, at about 60%. That describes work already classed as outside farming, so it does not settle our question. The occupation code for hired farm work is empty in 62% of the villages below the line, and in 98% of those in Odisha, which supports this reading. The two sources also differ on who counts as a worker, mainly for women. The Census covers all ages, against about 21 to 60 in the paper, and was taken about a year earlier. Among men only, the hired shares are 5% and 36%.

If the inference is right, part of the paper's 9-point fall could be a move from cultivation to paid work that may still be on a farm. The Census does not show that move either: its estimates for cultivators (+5.0 points) and hired farm work (-6.2 points) have the opposite signs, and neither is significant. The question stays open.

### Limits of the headline
- **Standard errors.** Allowing villages in one district to move together, the p-value is 0.07 instead of 0.03.
- **States.** Without Odisha the effect is -4.7 points (p = 0.26). Without Madhya Pradesh it is -6.7 (p = 0.19). Without Rajasthan it is -20.3 (p = 0.01).
- **Distance from the line.** With villages within 60 people instead of 84, it is -7.7 points (p = 0.11). A curved fit gives -5.7 (p = 0.32).
- **Other distances (added 29 December 2026, after publication).** We planned these checks before the run and left them out of the first version of this page. With villages within 40 or 50 people of the line, the fall is 5.8 points (p = 0.30) and 6.7 points (p = 0.20). Leaving out the villages closest to the line, within 2, 5 or 10 people, gives a fall of 9.9 points (p = 0.052), 10.9 points (p = 0.04) and 10.4 points (p = 0.10).
- **Baseline roads.** 4,525 of the 11,432 villages have a paved road in 2001 in one of the file's two records. With only villages that have none in either, it is -7.2 points (p = 0.07).
- **Planned checks.** The planned bandwidths above 84 people were not run, because the authors' full file was too large to transfer. These three found no problem:
  - Density: no jump in the number of villages at the line, within 84 people (-0.018, standard error 0.041, p = 0.66). A separate audit ran this one.
  - Balance: none of 11 checks on village features in 2001 is significant (lowest p = 0.14).
  - Anderson-Rubin interval, which allows for a weak link between the line and the roads: -17.5 to -1.0 points.

The sign is negative in every one of these runs. The precision is what fails.

### An extension we tested
We asked whether roads matter more near towns, where commuting is easier. We fixed the test in writing first. The data does not support it: the fall is -3.2 points in nearer villages and -19.2 in farther ones, and the difference is not significant in our main test (p = 0.23).

### What we conclude
The published result replicates exactly from the authors' file. It is a real pattern in that data, but a fragile one, and a second official source does not confirm it. We would not quote 9 points as a settled figure.

### How this was made
Claude, an AI (artificial intelligence) model, wrote the code and drafted the identification, theory and write-up files. Varun Singoor chose the paper and ratified the identification file and the test plan before estimation. The headline was cross-checked with a second software package, and a separate AI audit reproduced the main results with its own code. The first Census test used a wider sample and gave +3.7 points (-3.0 to 10.3); the version above, on the paper's own villages, was added after it. That first test is sensitive close to the line: without villages within 10 people of it, it gives +16.0 points (5.8 to 26.1). This sentence was added on 29 December 2026, after publication.

Code: https://github.com/CozyParker/replication-series

### Data sources and licences
- Asher, S. and P. Novosad (2020), replication data, openICPSR 109703, version 2. https://doi.org/10.3886/E109703V2. Not republished here.
- SHRUG (Socioeconomic High-resolution Rural-Urban Geographic Platform for India) 2.2, Development Data Lab: Population Census 2001 and 2011, PMGSY. Licence: CC BY-NC-SA 4.0 (Creative Commons Attribution-NonCommercial-ShareAlike). https://www.devdatalab.org/shrug
