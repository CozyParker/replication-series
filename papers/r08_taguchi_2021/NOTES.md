# Notes: r08_taguchi_2021
## Fixed before estimation (2026-12-28)
- Lag check: with controls taken one year before the project and IMF (International Monetary Fund) data starting in 1996, the largest values of all five controls equal the paper's Table 4 (14,340; 18,832; 325.03; 31,458; 21.76). Starting in 1995 gives a largest inflation of 709. One row decides that maximum (Belarus 1996), and the paper's own Table 4 has 7,894 values of GDP where our copy has 7,775 from 1997 on and 8,173 with 1996. So the paper may keep some 1996 projects. The rule was fixed before estimation and is kept. This is the main sample.
- Regression sample: 7,550 against 7,357 (2.6% more). The bar set in advance was 2%, so it is missed. Means also differ slightly (GDP (Gross Domestic Product) per capita 4,638 against 4,940). The project file is a later public version, not the authors' May 2021 download. The audit found that keeping 1996 and dropping blank support fields gives 7,306, 0.7% below the paper (sample_alternative.csv): 0.630, 0.141 and 0.217. It does not settle the paper's rule, because the counts of the controls match neither version.
- Investment of at least US$1 million: 53 projects fall below in our copy, and the paper's Table 4 also has 53 fewer values than projects.
- The version with 1996 projects kept (7,728) is reported beside the main one.

## Found in the results (2026-12-28)
- Published Table 7 appears to be a Poisson model run on the log of investment, not on dollars. The strongest evidence is column (e), by sector (log_check.csv): seven coefficients match ours on logs within 5%, and none on dollars. Support: 0.145 on logs and 0.212 on dollars, against 0.157. The t value is 13.3 on logs and 2.7 on dollars, against 9.7. In the paper's own tables, the least squares coefficients (outcome in logs) are 3.3 to 4.3 times the Poisson ones for support, GDP per capita, the exchange rate and the budget balance; the average log size in our copy is 4.2. This is an inference from the numbers. The authors have not been asked.
- A coefficient from the log version is not a percentage of dollars, so exp(0.157) = 1.170 does not measure a 17% gap.
- Repeated rows do not drive the result: 0.212 with all rows, 0.255 with one row per project.
- Standard errors: the paper does not say. The t values of the support terms in column (e) fit plain Poisson standard errors on logs. In column (a), neither the plain (8.8) nor the robust (13.3) t value equals the printed 9.7.
- Wild cluster bootstrap for least squares (null imposed, 9,999 draws, 120 countries): p = 0.0001 with the paper's sample, one row per project, and country fixed effects.
- Grade: the approved identification file names the dollar equation. On dollars the gap to 0.157 is 35%, so the rule gives Qualitative. On logs it is 8%, so Close. Varun chose Qualitative, on dollars, 2026-12-28.
- R (base) gives the same three coefficients and standard errors as Python.
