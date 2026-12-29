# Write-up: r07_fleta_asin_2024

Drafted by Claude, approved by Varun Singoor, 2026-12-27.

## Does more risk for the company bring more private money? A replication

**Paper:** Fleta-Asín, J. and F. Muñoz (2024), "Risk allocation schemes between public and private sectors in green energy projects", Journal of Environmental Management 357: 120650. https://doi.org/10.1016/j.jenvman.2024.120650

### The paper's theory
A contract that passes more of a project's risk to a private company also gives it more control over the assets. The authors draw on the property-rights work of Grossman and Hart (1986) and Hart, Shleifer and Vishny (1997). A company with more control has a stronger reason to run the project well, can take part in more of the work, and has more ways to earn. So contracts that pass on more risk should attract more private investment. This is the paper's first hypothesis, and the one we replicate.

### Method
The authors place each contract on a scale from 1 (management contract, least risk for the company) to 10 (rental). They relate this step to the log of private investment, holding fixed the period, region, technology and size of the project, and letting each country have its own starting level.

We wrote our own code and rebuilt the sample from public data: the authors' open version of the World Bank project database, the Database of Political Institutions, and World Bank renewable energy data. The sample has 2,215 renewable energy project records in 73 developing countries, from 1997 to 2019. They cover 2,007 distinct projects, because some projects are recorded in more than one year.

### Result against the paper
| | Paper | Ours |
|---|---|---|
| One step up the risk scale, log private investment | 0.359 | 0.359 |
| t-statistic | 2.36 | 2.36 |
| Project records | 2,215 | 2,215 |

The result replicates exactly. One step up the scale goes with about 43% more private investment. The paper's other models that include contract risk also match. On the full sample, the estimate has the sign and size the paper's theory predicts.

### Limits
**1. The link depends on Brazil.** Without Brazil the estimate falls to 0.067 and is not significant at the 5% level (p = 0.08). Leaving out any other single country keeps it significant. Within Brazil, the link comes from 130 rows of one contract type, BROT (Build-Rehabilitate-Operate-Transfer). Of these, 128 are nine utilities recorded again for most years. Without those 128 rows the estimate is 0.030 (p = 0.51); without all 130 it is 0.015 (p = 0.79). When repeated rows are merged into one per project, it is 0.065 (p = 0.11). If only the first year of each project is kept, it is 0.091 (p = 0.04). We ran the last four checks after seeing the Brazil result.

**2. The data does not show a rise at every step.** The theory expects each riskier type to attract more. BOO (Build-Own-Operate) sits one step above BOT (Build-Operate-Transfer), yet its estimate is lower, not higher (-0.36), though not significant at the 5% level (p = 0.06). These two types are 89% of the sample.

**3. It is an association, not a cause.** Governments and companies choose the contract. A stronger project may attract both a riskier contract and more money, and this data cannot separate the two.

**4. The data covers only projects with private participation.** It says nothing about projects that governments kept fully public.

**5. Project capacity is not always recorded in megawatts.** With only projects recorded in megawatts, the estimate is 0.288 and not significant (p = 0.11). We planned this check before the run. It was added here on 28 December 2026, after publication.

**6. The link is with project size, not with the private share.** The paper's outcome is total investment multiplied by the private share. We planned to test the two parts separately. One step up the scale goes with higher total investment (0.343, p = 0.015). The private share shows no clear change (0.016, p = 0.21). Limit 1 applies here too, because Brazil is included.

### Other planned checks
Limit 6 and the checks in this section were planned before the run and left out of the first version of this page. They were added on 29 December 2026, after publication.
- **Country fixed effects.** Comparing projects only within the same country, the estimate is 0.369 (p = 0.015). A bootstrap, a stricter test for uneven country groups, gives p = 0.038.
- **Rare contract types.** Without the 22 projects on steps 2 to 4, the estimate is 0.514 (p = 0.002). Without lease contracts only, it is 0.401 (p = 0.009).
- **World Bank support.** In the paper's Model 13, support from any listed bank goes with more private investment (0.342, p = 0.02). Counting only the 190 projects that name a World Bank Group lender, it is 0.183 (p = 0.002).
- **Not testable here.** Large investors may negotiate for contracts that give them ownership, so the link could run the other way.

### Differences in data and specification
- The World Bank has revised its renewable energy series since the paper. The average is 31.7 against 32.3. The main model does not use this variable.
- The paper's World Bank support variable matches the data only when any listed bank is counted: 1,157 projects. A World Bank Group lender is named in 190.
- Large and small hydro labels in the paper's Tables 2 and 3 differ from the source data. Table 4, which holds the main result, agrees with it.

### An extension we tested
We asked whether deeper finance could explain who carries the risk. The idea is that governments bear risk more cheaply where credit markets are thin, and companies take it on as markets deepen. We fixed the test in writing before running it. In 1,930 projects from 68 countries, credit to the private sector is not linked to the contract's risk step (-0.003 per 10 points of credit, p = 0.76), and no reliable threshold appears (p = 0.16). The idea is not supported in this data. This does not show that it is false.

### What we conclude
The paper's number can be rebuilt from public data, and its theory gives a clear reason to expect the link. The evidence for the link in this sample rests mainly on a small group of Brazilian utilities. Whether it holds more widely needs data where each project appears once.

### How this was made
Claude, an AI (artificial intelligence) model, wrote the code and drafted the identification, theory and write-up files. Varun Singoor chose the paper, ratified the identification and theory files, and confirmed the grade. The code runs from the raw files with one command and was cross-checked in R.

Code: https://github.com/CozyParker/replication-series

### Data sources and licences
- Fernández-Olmos, M., J. Fleta-Asín, T. Gómez-Aguas, F. Muñoz and C. Sáenz-Royo (2025), "Improved database of public-private partnerships from World Bank with imputed economic, institutional and conflict data", Zenodo. https://doi.org/10.5281/zenodo.14786273. Licence: CC BY 4.0 (Creative Commons Attribution).
- Cruz, C., P. Keefer and C. Scartascini (2021), "Database of Political Institutions 2020", Washington, DC: Inter-American Development Bank Research Department. http://dx.doi.org/10.18235/0003049. Licence: CC BY-NC-ND 3.0 IGO (Creative Commons Attribution-NonCommercial-NoDerivatives, Intergovernmental Organisation).
- World Bank, World Development Indicators, "Renewable energy consumption (% of total final energy consumption)", series EG.FEC.RNEW.ZS, original source International Energy Agency, updated 2026-12-16. Licence: CC BY 4.0.

### References
- Grossman, S. J. and O. D. Hart (1986), "The Costs and Benefits of Ownership: A Theory of Vertical and Lateral Integration", Journal of Political Economy.
- Hart, O., A. Shleifer and R. W. Vishny (1997), "The Proper Scope of Government: Theory and an Application to Prisons", Quarterly Journal of Economics.
