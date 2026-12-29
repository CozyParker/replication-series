# Write-up: r16_bracha_2025

Drafted by Claude, 30 December 2026.

## Do people watch prices more when inflation is high? A replication

**Paper:** Bracha, A., Tang, J. (2025), "Inflation Levels and (In)Attention", Review of Economic Studies 92(3): 1564-1594. https://doi.org/10.1093/restud/rdae063. The journal's text is behind a paywall, and we did not read it. We read the 2022 working paper through a web tool, the authors' code, and the tables in their public package.

### The idea
A central bank wants people to stop worrying about inflation. If prices rise slowly, there is little reason to follow them. When inflation climbs, people may start to watch again, and that can feed into wages and prices. So it matters if attention really moves with inflation. The authors do not claim that inflation is the cause, and neither do we.

### Method
Each month a survey asks people in the United States how prices will change over the next year. Some say that prices will go up "at the same rate" as now. They are asked for the rate. If they cannot name one, the authors read this as not knowing the present rate. The first measure of inattention is the share of these people who cannot name a rate. The regression compares it with inflation over the past 12 months, how much inflation moved in the last year, and unemployment, over 477 months from March 1982 to November 2021.

We built everything again in Python from the raw survey file. Our files for single people are the same as the authors' for all 258,205 of them, and so are the shares in all 477 months.

### Result against the paper
Change in the share who cannot name the rate, in points, for one more point of inflation:

| | Paper | Ours |
|---|---|---|
| **United States, monthly (headline)** | **-0.958 (0.265)** | **-0.958 (0.265)** |
| United States, single people | -1.231 (0.286) | -1.231 (0.286) |
| Euro area, monthly | -0.350 (0.054) | -0.350 (0.054) |
| Euro area, by country | -0.224 (0.062) | -0.224 (0.062) |

Standard errors in brackets. All 252 numbers in the authors' Tables 1, 2, 3, C.1 and C.2 match at the printed digits. The grade is Exact.

At 2% inflation the regression predicts that 11.3% cannot name the rate (interval 10.3 to 12.3), and at 6% it predicts 7.5% (5.6 to 9.4).

We searched once for an earlier replication by another team and found none.

### How sure can we be?
**The headline survives many checks.** It is significant without any single year (-0.86 to -1.08; without 2021 it is -1.08), without 2008 and 2009 (-1.06), without survey weights (-0.86), and with months of 30 or more answers (-0.89). Longer lags for the standard errors make no difference (p = 0.001 to 0.003), and a more cautious method gives p = 0.026. It is not a general habit of saying "don't know": the share of "don't know" to nine other questions does not move with inflation (+0.04, p = 0.44), and with that share as a control the headline is -0.99.

**But for the United States it rests on one slow change.** In the 1980s inflation was higher, and only about 6% could not name the rate. The share then climbed to 19% in 2002, while inflation was mostly low, and later settled near 12%. When we allow for that slow change, the link is smaller and not clear with a straight trend, and gone with a curved one:

| United States, one more point of inflation | Points | 95% interval |
|---|---|---|
| As in the paper | -0.96 | -1.48 to -0.44 |
| With a straight trend over time | -0.44 | -1.02 to +0.14 |
| With a curved trend | +0.01 | -0.58 to +0.59 |
| Changes over 12 months | +0.17 | -0.27 to +0.60 |
| March 1982 to 2001 only | -1.08 | -1.88 to -0.28 |
| March 1982 to 1992 only | -0.29 | -0.70 to +0.13 |
| 1993 to 2007 only | -0.31 | -1.80 to +1.18 |
| 2008 to 2021 only | +0.18 | -0.46 to +0.83 |
| 2002 to 2021 only | +0.43 | -0.29 to +1.16 |

With answers of single people the result is the same: -0.44 with a straight trend (p = 0.12) and 0.00 with a curve. We added this look later.

This does not show that the authors are wrong. Inflation itself fell over these years, so a trend can also take away a real effect. The intervals show what is ruled out: with the curve, in changes, and from 2002, an effect as large as -0.96 is ruled out. With a straight trend it is not, and about half of the effect remains.

**Which periods show the link?** It is clear in periods that hold part of the climb of the share, such as 1982 to 2001, 1986 to 1995 (-0.82, p = 0.029) or 1990 to 1999 (-1.74, p < 0.001). It is not clear before 1993 alone, or in any period we tried that starts in 1993 or later. So the American data mainly show a difference between two times. The authors describe this difference too: in their 2022 working paper they write that the share "is nearly double" after 2007, compared with the years before 1993. They also report that the monthly link holds on the years up to 2007, and without months of inflation above 5%. We find the same (-1.27, p = 0.012, and -0.91, p = 0.009). Their package no longer prints these two tests. It prints tests without recessions, without large errors and by generation (Table C.1), which we match. We ran the periods 1986 to 1995 and 1990 to 1999, those that start in 1993, and these two tests of the working paper after the audit.

**One step in place of a trend.** A single step in January 1993 fits best. With it, the share is 5.9 points lower before 1993, and inflation adds nothing (+0.06, p = 0.80). This depends on the date. With a step in any January from 1991 to 1998, what is left for inflation is between -0.14 and +0.06. With a step from 1986 to 1990 it is -0.62 to -0.38, and for 1987 it is still clear (p = 0.043). We added the step in 1993 after we had seen the other results, and the other dates after the audit.

**One look that favours the paper.** In a 2019 version the authors argued that attention changes only above a threshold near 3 to 4% inflation. If we count only the points of inflation above 3%, the link stays clear with a straight trend (-1.17, p = 0.008). The same holds above 4% (-1.71, p = 0.008). With a curved trend neither is clear (-0.09, p = 0.87, and -0.25, p = 0.76). The audit added this look.

**Two slow series can also look related by chance.** We moved inflation along the 477 months by every possible number of months. In 12% of these shifts the link looked as strong as the real one.

**In the Euro area the link holds better.** It comes from another survey question, and only 1.6% there answer "don't know" on average, against 10.7% in the United States. So -0.35 points is a large change for the Euro area, about a fifth of its average. It is still there with a straight trend (-0.25), a curved one (-0.14, p = 0.003), and in changes over 12 months (-0.12, p = 0.018). It is there with 36 lags and with the cautious errors (p = 0.001), before 2010 (-0.25) and after (-0.19). Only 1% of the shifts look as strong. By country it is there with a separate trend for each country (-0.19, p = 0.009 with errors that allow for links within countries), and without 1999 to 2002, when the euro came (-0.26, and -0.34 for the area).

It has two limits. With errors that allow for links within countries, p is 0.049 for the main result by country, and it goes above 0.05 without any one of 13 of the 19 countries (0.29 without Germany). With the authors' errors it is clear without any single country (-0.13 to -0.30). And when each year has its own effect, so that countries are compared with each other within a year, nothing is left (+0.03, p = 0.59). So the movement is common to the countries. The tests without single countries and without 1999 to 2002 were planned. We added those with trends, changes, 36 lags, cautious errors and years later, and those by half, by shifts and without single countries with the other errors after the audit.

### Who can name the rate?
We added a test of a theory. People learn from the inflation that they have lived through (Malmendier and Nagel, 2016). They used it to explain what people expect. We asked if it explains who knows the rate. The plan was fixed in writing before any estimate. We compare people within the same month, so all face the same inflation now. For each person we average inflation over their life, with more weight on recent years.

By the rule in our plan, **the theory is supported, but the result is fragile**. One more point of inflation lived through goes with 2.4 points fewer who cannot name the rate (interval -3.6 to -1.3, p = 0.0001). The smallest change this test could reliably find is 1.6 points. With a separate effect for each year of age it is -2.6 (p < 0.0001). It holds with other weights (-2.2 and -2.2), with a plain average since age 18 (-1.0, p = 0.0005), for people of 25 to 75 (-2.4), and for all people and any "don't know" about prices (-1.7).

Seven things make it fragile:
- **The test we used on the paper.** We moved the history of prices since 1914 along by some years, and built inflation lived through again from each false history. 19% of 54 false histories look as strong as the real one, and 11% are as strong in the same direction. So p = 0.0001 overstates how certain this is, as for the headline. The audit added this. The false histories are few and overlap, so it is a rough guide.
- **Years of birth.** If we also let the share follow a curve over years of birth, the effect shrinks to -0.7 and is not clear (p = 0.33). We added this later. So we cannot say that inflation lived through, and not something else about these generations, is the reason.
- **Years of interview.** It is not clear before 2000 (-0.6, p = 0.42), and after 2000 it is too large to take literally (-12.1). We added this later.
- **A general habit.** People with more inflation in their past also say "don't know" a little less often to the nine other questions (-0.4, p = 0.0009). With those answers as a control the effect is still -2.1.
- **Low inflation.** It is clear when inflation is below 2.5% (-3.1, p = 0.002) and not when it is higher (-1.1, p = 0.11). The difference between the two is a borderline case (-2.1, p = 0.047).
- **Plain shares are mixed.** Among people of 40 to 64, those born 1936 to 1955 did worse than those born 1956 to 1970 in 2000 to 2009 (12.0% against 10.4% could not name the rate), and better in 2010 to 2021 (9.5% against 10.6%). We added this look later.
- **It is small in daily terms.** People of the same month differ little in this measure: a typical difference is 0.4 points of inflation, or about 1 point in the share.

One more look says nothing for the theory. We added this look later. Without month effects, the effect of present inflation falls from -1.30 to -0.10 (p = 0.69) once inflation lived through is added. But inflation lived through is itself almost a trend over time: 90% of its variation lies between months. Its average in each month, the same for everyone, does the same (-0.08); the audit added that. So this only repeats the finding on slow change.

The authors had an opposite idea in a 2019 version: people who lived through high inflation may find low rates not worth attention. Our result does not fit that. They also show that the headline holds both for people who were 25 to 54 years old in 1973 to 1982 and for all others (Table C.1). We match that.

### The other planned checks
- **All people asked.** The share of all people who say "don't know" anywhere in the question on prices also falls with inflation (-0.61, p = 0.005). With a trend it does not (-0.15, p = 0.52), and from 2002 it rises (+0.57, p = 0.004). We added the last two later.
- **Who is in the group.** When inflation is higher, fewer people say "at the same rate" (-0.76, p < 0.001). The authors discuss this. They note that the group is larger when inflation is low, and that its income and education, compared with other people, fall when inflation is higher. They argue that this works against their result. With the size of the group as a control the headline is -1.12 (p < 0.001), so size does not explain it. The audit added that check.
- **Other ways to measure.** Inflation one month earlier: -0.96. Plain percent: -0.94. Months weighted by answers: -0.93. A model for yes or no answers: -1.26.
- **Same year of birth.** With a fixed effect for each year of birth, the effect for single people is -0.50 (p = 0.08).
- **The second measure.** The authors also look at errors in the rate that people name. When inflation is higher, a part of these errors that their model does not explain is larger. We match it (+0.134, p = 0.020). It holds with longer lags (p = 0.028 and 0.036). In the shifts along the months, 21% are as strong.
- **Plain averages.** The share is 11.7% in months with inflation below 2%, 11.6% at 2 to 3%, 10.1% at 3 to 4%, and 7.8% above 4%.

### What we did not test
We did not replicate the authors' index of inflation news (Tables B.1 and B.2), their models of expected inflation and of how firmly expectations are held (Tables D.1 to D.5), their model of several series together (Figure E.1), or the scatter plots. We found no test with a time trend in the 2022 working paper, but tests by years and by level of inflation, named above; the article may have one. The data end in November 2021, just as inflation rose fast. The years after that would be the best test. The package ends there, and the survey's own website could not be reached from the system we work on. In 2021 inflation was 4.4% on average, and 11.5% could not name the rate, about as many as in the ten years before. The survey is on the United States, and the group that is measured is small: 67 answers in a typical month. We did not ask the authors about any of this.

### What we conclude
The published numbers are right. In the American data, fewer people could not name the rate in the 1980s, when inflation was high, than later, when it was low. When we allow for slow change, the link is smaller and not clear with a straight trend, and gone with a curved one. We also see no clear link before 1993 alone, from 1993 to 2007, or from 2002. This is a strict test, and a link at high inflation is still clear with a straight trend. In the Euro area the link holds better. Who knows the rate may also depend on the inflation that people have lived through. Our planned test supports this, but the result is fragile and does not survive our harder tests.

### How this was made
Claude, an AI (artificial intelligence) model, chose the theory and the paper, wrote the code and drafted this page. The identification file and the theory test were locked before any estimate was run, and their checksums were posted in the project's work log at that time. Before the lock we had read two working papers, the authors' code and their result tables. A second software package reproduced the main results. No person has checked the numbers.

Code: https://github.com/CozyParker/replication-series

### Data sources and licences
- Bracha, A., Tang, J. (2024), replication package for "Inflation Levels and (In)Attention", Zenodo. https://doi.org/10.5281/zenodo.10652207. CC BY 4.0 (Creative Commons Attribution). It holds answers from the Surveys of Consumers, University of Michigan. We publish no answers of single people.
- Consumer prices from 1913: Bureau of Labor Statistics, Consumer Price Index for All Urban Consumers, not seasonally adjusted, from the copy at https://github.com/datasets/cpi-us (public domain).
- Malmendier, U., Nagel, S. (2016), "Learning from Inflation Experiences", Quarterly Journal of Economics 131(1): 53-87.
