# Write-up: r08_taguchi_2021

Drafted by Claude, approved by Varun Singoor, 2026-12-28.

## Are projects backed by development banks larger? A replication

**Paper:** Taguchi, H. and K. Yasumura (2021), "Financial Additionality of Multilateral Development Banks in Private Participation in Infrastructure Projects", Sustainability 13(15): 8412. https://doi.org/10.3390/su13158412

### The paper's theory
A development bank adds something only if it brings money that the market would not offer by itself. The paper calls this financial additionality. A bank such as the World Bank can lend for longer, carry political risk, and signal to other lenders that a project is sound. If that works, projects with a development bank should be larger than similar projects without one. The paper tests this size gap. It does not test which of these reasons is behind it.

### Method
The paper compares the total investment in projects with and without support from a multilateral development bank. It holds fixed the year and five facts about the country's economy in the year before: total output, output per person, inflation, the exchange rate and the government's budget balance.

It does this in two ways. The first is OLS (Ordinary Least Squares) on the log of project size. The second, which the authors prefer, is PPML (Poisson Pseudo Maximum Likelihood), a method that can work on size in dollars directly.

We wrote our own code and rebuilt the sample from public data. It has 7,550 project records in 120 countries, from 1997 to 2020. Of these, 1,052 have development bank support.

### Result against the paper
| Estimate for bank support | Paper | Ours | Gap |
|---|---|---|---|
| PPML on dollars, as the paper's equation says | 0.157 | 0.212 | 35% higher |
| PPML on the log of size | 0.157 | 0.145 | 8% lower |
| OLS on the log of size | 0.671 | 0.646 | 4% lower |
| Project records | 7,357 | 7,550 | 2.6% more |

The grade is Qualitative: the same sign, both significant at the 5% level with robust standard errors, and more than 25% apart. It uses the first row, because that is the equation the paper writes down.

Supported projects are larger in every version. In dollars, their average investment is about 24% higher.

### What the 0.157 means
The paper reports exp(0.157) = 1.170. For a model run on dollars, that means about 17% larger. The paper notes that this is close to a simple comparison: supported projects average 18% more than all projects.

Our rebuild suggests that the published table was estimated on the log of size instead. The number 0.157 alone does not settle it, because our dollar estimate is too imprecise to rule it out. The paper's sector column does separate the two:

| Table 7, column (e) | Paper | Ours, logs | Ours, dollars |
|---|---|---|---|
| Support, energy projects | 0.139 | 0.140 | 0.200 |
| Support, transport projects | 0.095 | 0.093 | 0.146 |
| Support, other projects | 0.332 | 0.318 | 0.867 |
| Energy | 0.731 | 0.722 | 2.452 |
| Transport | 0.872 | 0.871 | 3.058 |
| Other | 0.538 | 0.535 | 1.983 |
| Log of output per person | 0.072 | 0.075 | 0.320 |

We added this check after the first results, during an audit. The paper's list of variables also gives investment in logs, while its equation has it in dollars.

On the log scale, 0.157 is not a percentage of dollars. This is our inference from the numbers, and we have not asked the authors.

### Why the two methods differ
OLS on logs compares typical projects and gives a gap of about 91%. PPML on dollars compares averages and gives about 24%. A few very large projects pull the averages together. In our sample the middle project is worth USD (United States Dollar) 120 million with support and USD 66 million without it. The averages are USD 272 million and USD 228 million.

### Limits
**1. It is an association, not a cause.** Development banks may pick projects that are already large. This data cannot separate that from an effect of the bank.

**2. In dollars, the gap is at the edge of statistical significance.** Projects in one country are not independent of each other. Allowing for that, the p-value is 0.050. Without Brazil it is 0.16. With all countries in, but each country's own average removed, the gap is 19% and the p-value is 0.14. The gap on logs stays significant in all of these.

**3. Our sample is not identical.** It has 2.6% more projects than the paper's. We had set a limit of 2% before estimating. We use a later public version of the project data, cleaned by other researchers. Another rule, which keeps 1996 and drops projects with a blank support field, gives 7,306 projects, 0.7% fewer than the paper. The estimates barely move: 0.217 in dollars and 0.141 in logs.

**4. The support field has blanks.** It is empty for 426 of the 8,186 records we started with, most of them from 2019 and 2020. We count these as no support, as the paper's totals suggest. Leaving them out gives 0.218 instead of 0.212.

### Further checks
- **Counting each project once.** Some projects are recorded in several years. With one record per project, the gap is 29%, not 24%. Repeated Brazilian records drove our first replication. They do not drive this one. If each country's own average is removed as well, the gap is 25% and the p-value is 0.11.
- **Leaving out one country at a time.** The estimate changes little, from 0.169 to 0.282, but its precision does. The p-value is above 0.05 in 73 of the 120 runs.
- **Adding sector and contract type.** The estimate is 0.279 (p = 0.007).
- **Including very small projects.** The main sample keeps projects of at least USD 1 million. With the smaller ones included, there are 7,594 records and the estimate is 0.219 instead of 0.212 (p = 0.04).
- **A second way to get the p-value.** For the log version by OLS, we also ran a wild cluster bootstrap, a method that re-draws the data by country. The p-value is 0.0001, so the gap on logs stays significant.

### An extension we tested
We asked whether development banks matter more where local banks lend little. We fixed the test in writing before running any regression. In 6,315 projects from 114 countries, the size gap does not shrink as private credit deepens. It grows (+0.069 per 10 points of credit, p = 0.003), and that growth comes from China. Without China it is 0.015 (p = 0.67). Within countries over time there is no clear change (p = 0.49). The idea is not supported in this data. This does not show that it is false.

### What we conclude
The paper's main message holds in direction: projects with development bank support are larger. The size of the gap depends on how it is measured, and a 17% gap is not the figure we would quote. In dollars we find about 24%, with wide uncertainty.

### How this was made
Claude, an AI (artificial intelligence) model, compared 15 papers, chose this one on written scores, wrote the code and drafted the identification, theory and write-up files. Varun Singoor ratified the identification and theory files and confirmed the grade. The three main estimates were cross-checked in R.

Code: https://github.com/CozyParker/replication-series

### Data sources and licences
- Fernández-Olmos, M., J. Fleta-Asín, T. Gómez-Aguas, F. Muñoz and C. Sáenz-Royo (2025), "Improved database of public-private partnerships from World Bank with imputed economic, institutional and conflict data", Zenodo. https://doi.org/10.5281/zenodo.14786273. Licence: CC BY 4.0 (Creative Commons Attribution).
- International Monetary Fund, World Economic Outlook Database, April 2021. https://www.imf.org/en/Publications/WEO/weo-database/2021/April. Used under the Fund's terms; the file is not republished here.
- World Bank, World Development Indicators, "Domestic credit to private sector (% of GDP)", series FS.AST.PRVT.GD.ZS (GDP is gross domestic product). Licence: CC BY 4.0. Used only in the extension.

The paper is open access under CC BY 4.0. Its published values are shown beside ours so that the match can be checked.
