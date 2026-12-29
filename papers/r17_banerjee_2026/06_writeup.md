# Write-up: r17_banerjee_2026

Drafted by Claude, 30 December 2026.

## Can a few police checkpoints cut road accidents at night? A replication

**Paper:** Banerjee, A., Duflo, E., Jean, L.-M., Keniston, D., Singh, N. (2026), "The Efficient Deployment of Police Resources: Theory and New Evidence from a Randomized Drunk Driving Crackdown in India", forthcoming in Econometrica. Working paper: https://www.nber.org/papers/w26224. We read the authors' version through a web tool, but not its last tenth, and the list of its appendix tables. We also read the authors' code and the tables in their public package.

### The idea
Drunk drivers can learn. If police always stand at the same place, drivers go around it. If the place changes, they cannot. So the authors ask if the police should stay at the best place or move.

### Method
The study worked with 183 police stations in Rajasthan, India. A lot decided which stations got checkpoints against drunk driving, on one, two or three evenings a week, from 7 to 10. In some stations they were always at the best place. In others they rotated between three places. In the main round 60 stations got none, 63 fixed and 60 rotating ones. A pilot ran in September and October 2010, the main round from September to November 2011.

We compare night accidents recorded by the police in each station and month. The checkpoint period and the 90 days after it count together. We built everything again in Python from the daily and monthly accident files. All 5,090 rows are the same as in the authors' own file.

**Two kinds of teams.** A lot also decided who ran the checkpoints: the station's own staff, or a team from the police lines (the district's reserve). The paper's equation has a separate term for the second kind. So the numbers for rotating and fixed checkpoints in the tables below are for stations with their own staff. We also give the average over both kinds of teams.

The effect is that of being chosen for checkpoints, not of checkpoints that took place. Surveyors visited some of them, and 63% of those had taken place (Table 2 of the paper, which we did not replicate). For 29% of the planned checkpoints the authors have no data on this.

### Result against the paper
Change in accidents or deaths for each station and day:

| At night | Paper | Ours |
|---|---|---|
| **Accidents, rotating checkpoints (headline)** | **-0.0116 (0.0038)** | **-0.0116 (0.0038)** |
| Accidents, fixed checkpoints | -0.0027 (0.0039) | -0.0027 (0.0039) |
| Deaths, rotating checkpoints | -0.0057 (0.0032) | -0.0057 (0.0032) |
| Deaths, fixed checkpoints | -0.0035 (0.0027) | -0.0035 (0.0027) |
| Accidents, all checkpoints together | -0.0069 (0.0034) | -0.0069 (0.0034) |

Standard errors in brackets. All 376 numbers we checked in the package's Tables 3, 4, A1, A2 and A5 match at the printed digits. We did not compare 16 constants in Tables A1 and A5. The grade is Exact. That word describes the published numbers, not how strong the result is.

**What it means.** A station without checkpoints has about one night accident a month. This is the change with checkpoints:

| Night accidents | Percent | For each station and month | For each 100 planned checkpoints |
|---|---|---|---|
| Rotating, own staff (headline) | -35% (-58 to -12) | -0.35 (-0.57 to -0.12) | -6.4 (-10.6 to -2.3) |
| Rotating, average over both teams | -30% (-49 to -11) | -0.30 (-0.48 to -0.11) | -5.5 (-8.9 to -2.0) |
| Fixed, own staff | -8% (-31 to +15), not clear | -0.08 (-0.31 to +0.15) | -1.6 (-6.1 to +2.9) |
| Fixed, average over both teams | -4% (-24 to +16), not clear | -0.04 (-0.24 to +0.16) | -0.8 (-4.7 to +3.2) |

95% intervals in brackets. With a team from the police lines the effect of rotating checkpoints is -0.0080 (p = 0.013), or 24%. The difference between the two kinds of teams is not clear (+0.0036, p = 0.27). The authors report the 35% too. We added the averages over both teams after the audit.

For all checkpoints together, the authors' summary is 17% fewer night accidents and 25% fewer night deaths. Rotating checkpoints on one, two or three nights a week give -0.0099, -0.0102 and -0.0152 (Table A2).

We searched once for an earlier replication by another team and found none.

### How sure can we be?
**The headline is strong.** We report fixed checkpoints beside it.
- **A new lot.** We drew the groups again 2,000 times. Only 3 draws gave an effect as large by chance (0.15%). For all checkpoints together it is 3%. For fixed checkpoints it is 45%, and 26% for their deaths.
- **Few stations.** A method made for few groups (wild bootstrap) gives p = 0.003 (9,999 draws). Without any single station the effect is -0.0103 to -0.0127, and without any single district -0.0089 to -0.0145. It is significant each time.
- **Other ways to measure.** Without weights it is -0.0105 (p = 0.022), and with separate month effects in each district -0.0117. A model for counts gives -27% (p = 0.004). For fixed checkpoints the three are -0.0012 (p = 0.76), -0.0027 (p = 0.52) and -7% (p = 0.54).
- **Many results.** The authors test accidents and deaths, by night and by day, for two kinds of checkpoints. With a strict correction for four night results p is 0.011, and for all eight results 0.022.
- **Before the start.** The groups had similar numbers before the main round: 0.034, 0.034 and 0.041 night accidents a day without checkpoints, with fixed and with rotating ones (p = 0.27). Past accidents, highways and towns were also alike (p from 0.49 to 0.93). A false start in April 2011 shows nothing for rotating checkpoints (-0.0037, p = 0.33). For fixed ones it shows a fall in night deaths that should not be there (-0.0058, p = 0.040), and night accidents point the same way (-0.0063, p = 0.082). These are two of four such tests.
- **Which months to compare with.** With only earlier months it is -0.0109, with only later months -0.0151. With one number for each station and its level before, it is -0.0097 (p = 0.014). We added these three looks later.

**Rotating beats fixed for accidents.** The difference is -0.0089 (interval -0.0157 to -0.0021, p = 0.010). For deaths it is not clear (-0.0022, p = 0.46).

**Deaths are less certain.** At night, rotating checkpoints go with 34% fewer deaths, but the interval runs from a fall of 73% to a rise of 4% (p = 0.080, as the authors report). In 4% of the new draws the effect is as large, and in 7% if we count its standard error too. A model for counts gives -25% (p = 0.060). Without weights p is 0.13, and with month effects in each district 0.16. After the correction for four results it is 0.24. For each 100 planned rotating checkpoints it would be 3.1 deaths fewer (from 6.7 fewer to 0.4 more). The average over both teams is -31% (p = 0.080), added after the audit.

For fixed checkpoints deaths fall by 21% (p = 0.20), or 2.0 for each 100 planned (from 5.2 fewer to 1.1 more). A model for counts gives -18% (p = 0.22), without weights it is -0.0030 (p = 0.30), and with month effects in each district -0.0021 (p = 0.45).

**All hours together, no clear change.** For day and night together, accidents change by -0.0062 with rotating checkpoints (p = 0.30) and by -0.0042 with fixed ones (p = 0.49). With January and February 2012, when night and day were not told apart, it is -0.0009 (p = 0.87) and -0.0035 (p = 0.53). By day, accidents with rotating checkpoints go up by 0.0055, but that is not clear (p = 0.33). The authors suggest that drivers may have moved their trips to earlier hours. Day accidents are many and vary a lot, so they can hide the change at night. Deaths by day and night fall by 0.0077 with rotating checkpoints (p = 0.19) and by 0.0087 with fixed ones (p = 0.036); with those two months it is -0.0039 (p = 0.43) and -0.0058 (p = 0.13).

**When in the evening?** The files of 2010 and 2011 hold the hour. With rotating checkpoints accidents fall by 0.0051 from 7 to 10, when the police were there (p = 0.071), by 0.0035 from 5 to 7 (p = 0.20), and by 0.0011 both from 10 to midnight (p = 0.41) and from midnight to 5 (p = 0.49). From 5 in the morning to 5 in the evening the change is -0.0020 (p = 0.68). So the hours show no sign that accidents moved to the day, but no single row is clear. This has a limit: hours are known for 2010 and 2011 only. In those months the authors' day mark shows almost no rise either (+0.0016, p = 0.77). The larger rise by day comes with the months of 2012, which have no hours. So we cannot rule out the authors' idea. We added the look by day mark after the audit. Accidents without an hour go up a little (+0.0028, p = 0.15). With fixed checkpoints no group of hours shows a clear change.

**What counts as night?** The paper uses a day or night mark in the police files. The mark does not always fit the hour written beside it: of 178 days whose only accident was in the hour after midnight, 62% carry the night mark. So we also counted night in other ways, for 2010 and 2011, the months with hours. Rotating checkpoints, own staff, same months in each row:

| Night is | Change | Percent | p | Gap to the mark |
|---|---|---|---|---|
| The mark, as in the paper | -0.0116 | -33% | 0.001 | |
| 7 in the evening to 5 in the morning | -0.0073 | -21% | 0.032 | -0.0043 (p = 0.015) |
| 6 in the evening to 6 in the morning | -0.0084 | -18% | 0.026 | -0.0031 (p = 0.19) |
| Sunset to sunrise | -0.0080 | -19% | 0.033 | -0.0036 (p = 0.11) |
| 5 in the evening to midnight | -0.0097 | -20% | 0.020 | -0.0019 (p = 0.55) |

So the effect holds in each count. It looks smaller by the hour, but the gap is clear only in the first of the four comparisons. The mark also has a point in its favour: it partly follows darkness. At 6 in the evening it says night for 41% to 43% of accidents from December to February, and for 13% to 22% from April to August. The hours have mistakes too, so we cannot say which count is better. For fixed checkpoints no count shows a clear change. We added the counts by the hour later, and the one by sunset, the gaps and the look at darkness after the audit.

**Does it last?** With rotating checkpoints night accidents are lower during the round (-0.0115, p = 0.014) and in the 90 days after it (-0.0114, p = 0.021), as the authors say. For fixed ones neither is clear (+0.0008, p = 0.87, and -0.0069, p = 0.16). With 60 days in place of 90 the headline is -0.0127, and with 120 days -0.0077 (p = 0.030). For deaths, neither period is clear for either kind. The evidence for the time after is thin. Two of the three months after the main round have no split into day and night, so it rests mostly on the end of November and December 2011. From March 2012 on, stations that had rotating checkpoints no longer have fewer night accidents. In some months the fixed stations lie above the others: night accidents from June to October 2012 (+0.0099, p = 0.048) and night deaths from November 2010 to January 2011 (+0.0088, p = 0.004). Both are against April to August 2011, when fixed stations were low. In the 90 days after the pilot, though, accidents fell in stations that had fixed checkpoints in the pilot (-0.0175, p = 0.004), and so did deaths (-0.0084, p = 0.013). They did not clearly fall with rotating ones (accidents -0.0052, p = 0.29). The two numbers for deaths in fixed stations point in opposite ways because they answer different questions. The first (+0.0088) takes stations by the lot of the main round and compares with April to August 2011. The second (-0.0084) takes only stations with checkpoints in the pilot. We added all of these looks at single periods later: from March 2012 on, June to October 2012, November 2010 to January 2011, and after the pilot.

**The two rounds apart.** The effect is the same size in both, but clear only in the main round (-0.0135, p = 0.005; pilot -0.0120, p = 0.23). Without stations that also had checkpoints in the pilot, the main round gives -0.0132 (p = 0.011). For fixed checkpoints accidents are not clear in either round (-0.0022 and -0.0047). Deaths are not clear in either round, for either kind.

**The design was just large enough.** The smallest change that it could reliably find is 0.0107, and the headline is 0.0116. For deaths it is 0.0090, more than what was found. For fixed checkpoints it is 0.0108 accidents, so a smaller effect of fixed checkpoints may be missed.

### Where do checkpoints help most?
We added a test of a theory. Harm is concentrated in few places, so police effort should pay most there. Weisburd (2015) shows this concentration for crime. We ask if it helps to place checkpoints against accidents. The rival view is close to the authors' own: drivers avoid checkpoints, and busy areas offer more roads around them. The plan was fixed in writing before any estimate. It uses accidents in 2008 to 2010. The year 2010 holds the pilot and some months of the result itself. After the audit we ran the test again with 2008 and 2009 only, and nothing changes: -0.0096 for rotating checkpoints (p = 0.003), -0.0085 for all together (p = 0.003), and still not clear in percent (p = 0.36). We found no such test by the authors in what we could read.

By the rule in our plan, **the theory is supported: more accidents are avoided where more happened before**. For stations one step (one standard deviation) higher in past accidents, rotating checkpoints prevent 0.0090 more night accidents a day (p = 0.003). For all checkpoints together it is 0.0081 (p = 0.003). The smallest step this test could reliably find is 0.0084.

| Stations by accidents in 2008 to 2010 | Night accidents a month without checkpoints | Change with rotating checkpoints | p |
|---|---|---|---|
| Fewest (55 to 89) | 0.46 | 0.00 | 0.97 |
| Middle (90 to 152) | 0.91 | -0.44 | 0.010 |
| Most (154 to 522) | 1.64 | -0.61 | 0.006 |

The difference between the top and the bottom third is clear (p = 0.014). The result holds without any single station (p at most 0.005), in 2,000 new draws of the lot (0.45% as large, and 0.25% for all checkpoints), and for night deaths (-0.0062, p = 0.036). For accidents by day it is not there, as it should be (p = 0.70). It is not about highways: with rotating checkpoints, stations on a national highway show no larger effect (p = 0.73), and past accidents still count beside them (-0.0091, p = 0.002). A false start in April 2011 shows nothing (-0.0021, p = 0.65). We added that last look later.

**But it is mostly that busy stations have more to lose.** In percent, the effect of rotating checkpoints does not clearly grow with past accidents (p = 0.44). By thirds it is +8%, -39% and -28%. The first of these is very uncertain (interval -39% to +91%). For all checkpoints together the percent effect leans towards growth (p = 0.087), and for fixed ones too (p = 0.062), which would favour the theory, but neither is clear. We added the percents by thirds and for all checkpoints together later. So the lesson is about where to send few police, and not that drivers in busy places react more. It does not go against the paper.

For fixed checkpoints the effect also grows with past accidents (-0.0069 for each step, p = 0.035). But in no third is the change clear on its own (+0.0047, -0.0035 and -0.0099).

### Small points in the data
- One station has no accident records for 2010 and 2011. In the authors' file, its months from September 2010 to January 2011 and from September to December 2011 count as zero night accidents, and its other months are left out. The authors also set one accident for December 2011 by hand. Without that station the headline is -0.0118. We added this look later.
- In the table on neighbouring stations (A5, second part), the regression holds the own effect of fixed checkpoints, but not of rotating ones. With both, neighbours still show no clear change in night accidents, and the headline is -0.0112. By day, accidents go up in stations within 10 kilometres of fixed checkpoints (+0.0061, p = 0.019). It is one of 18 such numbers. We added this look later.

### What we did not test
We did not replicate the authors' model of how drivers learn, and all that is computed from it (Tables 8, 9, A10 to A13 and the figures). That includes their advice on the best way to run a crackdown. We did not replicate the counts of drunk drivers and passing vehicles (Tables 5 to 7, A3, A4, A6), the effect of single checkpoints on the next days (A7), prosecution and compliance (A8, A9), or the description of the sample (Tables 1 and 2). We did not weigh costs. The accident files do not say if a driver was drunk. The police record the accidents and also run the checkpoints. We cannot test if that changed what was written down. The study covers one Indian state in 2010 to 2012. We did not ask the authors about any of this.

### What we conclude
The published numbers are right, and the main one is strong. Police checkpoints that rotate between places cut night accidents, by about a third with the paper's measure. If we count night by the hour or by sunset, the fall looks smaller, about a fifth, but it is still clear. For checkpoints that always stand at the same place we see no clear effect. Fewer deaths at night are likely but not certain. Most accidents were avoided where many had happened before, mainly because there were more to avoid.

### How this was made
Claude, an AI (artificial intelligence) model, chose the theory and the paper, wrote the code and drafted this page. The identification file and the theory test were locked before any estimate was run, and their checksums were posted in the project's work log at that time. Before the lock we had read the authors' text, code and result tables. A second software package reproduced the main results. No person has checked the numbers.

Code: https://github.com/CozyParker/replication-series

### Data sources and licences
- Banerjee, A., Duflo, E., Jean, L.-M., Keniston, D., Singh, N. (2026), replication package, Zenodo. https://zenodo.org/records/20935306. The licence file of the package says CC BY 4.0 (Creative Commons Attribution). Its README file says that the data are under CC BY-NC (no commercial use). We treat the data as non-commercial and do not publish them again. The police stations have no names in it.
- Weisburd, D. (2015), "The Law of Crime Concentration and the Criminology of Place", Criminology 53(2): 133-157. We did not read its full text.
