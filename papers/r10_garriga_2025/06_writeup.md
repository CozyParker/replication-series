# Write-up: r10_garriga_2025

Drafted by Claude, 29 December 2026.

## Do more independent central banks mean lower inflation? A replication

**Paper:** Garriga, A. C. (2025), "Revisiting Central Bank Independence in the World: An Extended Dataset", International Studies Quarterly 69(2): sqaf024. https://academic.oup.com/isq/article/69/2/sqaf024/8108275

### The idea
A government that controls the central bank can be tempted to print money or keep interest rates low before an election. Prices then rise. A law that keeps politicians away from the bank should hold inflation down.

The paper's main work is a new dataset: how independent the law makes the central bank, in 192 countries, up to 2023. It then shows that countries with more independent banks have lower inflation the next year. The author says that this comparison is not meant to test the effect of independence. We replicate it, and then ask how much weight it can carry.

### Method
Each country gets a score between 0 and 1 for each year, from its central bank law. The paper relates the logarithm of inflation to last year's score and last year's inflation, across all countries and years. This is an association. It would show a cause only if countries with independent banks did not differ in other ways that also lower inflation.

We wrote our own code and ran it on the author's published file: 7,726 country-years, 186 countries, 1971 to 2022.

### Result against the paper
| Independence score used, and sample | Paper | Ours | Country-years |
|---|---|---|---|
| Author's score, all data (headline) | -0.127 (0.021) | -0.127 (0.021) | 7,726 |
| Garriga (2016) score | -0.120 (0.021) | -0.120 (0.021) | 5,646 |
| Author's score, same rows | -0.119 (0.022) | -0.119 (0.022) | 5,646 |
| Bodea and Hicks score | -0.111 (0.021) | -0.111 (0.021) | 5,154 |
| Author's score, same rows | -0.109 (0.020) | -0.109 (0.020) | 5,154 |
| Romelli score | -0.094 (0.022) | -0.094 (0.022) | 5,454 |
| Author's score, same rows | -0.144 (0.026) | -0.144 (0.026) | 5,454 |

Standard errors in brackets. Each estimate is the gap in the logarithm of inflation between the lowest and the highest possible score. The grade is Exact. It shows that the published numbers follow from the published file. It does not test how the scores were built.

### One row out of 7,726
Inflation can be negative, and a negative number has no logarithm. The file solves this by adding 25.29964 to every value first. That is just above the lowest value in the data, Iraq in 1981. So Iraq's value becomes almost zero, and its logarithm is -11.63, where the average is 3.55.

That one value enters two rows. Without them the headline falls by about a quarter, from -0.127 to -0.097. It stays clearly different from zero (95% interval -0.130 to -0.063). The value itself, -25.3%, is not measured consumer price inflation. The consumer price figure is missing, and the file fills the gap with 0.919 times another measure, the GDP (Gross Domestic Product) deflator.

### Does it survive the world's own trend?
Between the 1980s and the 2010s, 75% of countries raised their average score and 87% saw typical inflation fall (126 countries with data for both decades; counted after the results). Two things that move together over time can look linked when they are not. The paper's comparison does not remove this trend.

| Comparison | Estimate | 95% interval | p |
|---|---|---|---|
| Headline, years within a country not treated as separate evidence | -0.127 | -0.197 to -0.058 | below 0.001 |
| World trend removed | -0.063 | -0.113 to -0.014 | 0.01 |
| World trend removed, and each country compared only with itself | -0.161 | -0.306 to -0.017 | 0.03 |
| The same, without Iraq in 1981 | -0.112 | -0.203 to -0.021 | 0.02 |

The link gets smaller or less certain, but it does not go away. The third row is the hardest test. Only the 153 countries whose score changed at least once tell us anything there.

**In plain terms.** We repeated that test with a standard measure that needs no added number and that keeps very high inflation from dominating: inflation divided by one plus inflation. The estimate is -3.0 points (95% interval -5.3 to -0.7) from the lowest to the highest score. A typical strengthening of the law raises the score by 0.17 (the median of all rises in the sample). For a country with 10% inflation, that goes with about 0.6 percentage points less inflation the next year (range 0.1 to 1.1). This conversion was added after the results.

### The other planned checks
- **Without last year's inflation:** -0.747 in the paper's model and -0.814 when each country is compared with itself, both with p below 0.001. With the world trend also removed, it is -0.411 (p = 0.005). The paper reports that its result holds in the first two versions.
- **The standard measure in the headline model:** -2.5 points, p below 0.001.
- **Measured consumer prices only:** -0.118 in the headline model (p below 0.001) and -0.083 in the hardest test (p = 0.048, interval -0.166 to -0.001). In the full sample, 1,045 of the 7,726 inflation values are filled in: 795 by the deflator rule above, and 250 from a source we could not identify. At the audit's request we also ran this sample without one country at a time. The hardest test then misses the 5% level in 63 of 178 runs. The standard measure on the same rows gives -2.5 points (p = 0.02).
- **Without years of inflation above 100%:** -0.121 (p = 0.001) and -0.140 (p = 0.02).
- **Without OECD (Organisation for Economic Co-operation and Development) countries:** -0.145 (p below 0.001) and -0.246 (p = 0.03).
- **Leaving out one country at a time:** the headline stays between -0.135 and -0.094, and the hardest test between -0.198 and -0.112. Both stay significant every time.
- **Three periods, hardest test:** +0.212 for 1971 to 1989 (p = 0.73), -0.153 for 1990 to 2007 (p = 0.13) and -0.045 for 2008 to 2022 (p = 0.39). No period is significant alone. The link needs the long record.
- **India:** the score is 0.295 from 1970 to 2015 and 0.350 from 2016. One small change in one country cannot show an effect, so we give no estimate.

### An extension we tested
Does the law matter more where leaders cannot ignore it? Bodea and Hicks (2015) argue so. Garriga and Rodriguez (2020) report a stronger link in more democratic countries, in 118 developing countries from 1980 to 2013. We fixed the test in writing before any regression. In democracies, the idea goes, leaders cannot brush the law aside, so independence should lower inflation more there. The data does not support this. The link is almost the same at both ends of the democracy scale (difference -0.3 points, 95% interval -5.0 to 4.4, p = 0.90). Without last year's inflation it is -11.8 points, p = 0.12. Leaving out one country at a time, the difference stays between -1.3 and +0.5 points and is never significant. The test could reliably find only a difference of 6.7 points or more. Our sample and model differ from those of the 2020 paper, so this does not overturn its result.

A rival view, from Acemoglu and others (2008), says that reform matters most in the middle: strong leaders undo it, and countries with strong limits need it less. They measure limits on leaders; our democracy score is a stand-in. We find some signs of that. The link is -7.8 points in the middle group, -2.8 in democracies and +0.9 in autocracies. The middle group differs clearly from autocracies (p = 0.01), but not from democracies at the 5% level (p = 0.07). By the rule we had fixed, the rival view is not confirmed either.

### What we did not test
We did not replicate the paper's unemployment table, its counts of reforms or its maps, and we did not check the scores against the laws themselves. We could not open the paper's online appendix, so our two versions without last year's inflation are not compared with its figures. The comparison of each country with itself, with last year's inflation included, has a small known bias when the record per country is short. Legal independence is also not the same as independence in practice.

### What we conclude
The numbers replicate exactly, in all seven columns. The link is smaller than the headline once one odd value is set aside, and about half as large once the world trend is removed. When each country is also compared only with itself, it is larger than the headline but much less certain. It passes the 5% test in every check we planned for the full period, but only just when we use measured consumer prices alone (p = 0.048). It is not proof of a cause: countries may free their central banks at the moment they decide to fight inflation in other ways too.

### How this was made
Claude, an AI (artificial intelligence) model, chose the theory and the paper, wrote the code and drafted this page. The identification file and the theory test were locked before any regression was run, and their checksums were posted in the project's work log at that time. Before the lock we had read the author's code, counted the sample and seen the lowest and highest inflation values, which is how we knew about Iraq. A second software package reproduced the headline, the hardest test and the theory test. A separate AI audit recomputed the results with its own code. It first failed this page on four points of reporting, which were then corrected. No person has checked the numbers.

Code: https://github.com/CozyParker/replication-series

### Data sources and licences
- Garriga, A. C. (2025), Replication Data for: Revisiting Central Bank Independence in the World: An Extended Dataset, Harvard Dataverse. https://doi.org/10.7910/DVN/NWUUEY. Licence: CC0 1.0 (Creative Commons public domain dedication). The file includes inflation from the World Bank's World Development Indicators and democracy scores from the Polity project.
- Acemoglu, D., Johnson, S., Querubin, P., Robinson, J. A. (2008), "When Does Policy Reform Work? The Case of Central Bank Independence", Brookings Papers on Economic Activity, Spring 2008. https://www.brookings.edu/wp-content/uploads/2008/03/2008a_bpea_acemoglu.pdf
- Bodea, C., Hicks, R. (2015), "Price Stability and Central Bank Independence: Discipline, Credibility, and Democratic Institutions", International Organization 69(1): 35-61. The table's Bodea and Hicks score is an updated version of theirs.
- Garriga, A. C. (2016), "Central Bank Independence in the World: A New Data Set", International Interactions. Data: https://doi.org/10.7910/DVN/I2BUGZ
- Garriga, A. C., Rodriguez, C. M. (2020), "More effective than we thought: Central bank independence and inflation in developing countries", Economic Modelling 85: 87-105.
- Romelli, D. (2022), "The political economy of reforms in Central Bank design: evidence from a new dataset", Economic Policy 37(112): 641-688.
