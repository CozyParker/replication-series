# Notes: r10_garriga_2025 (cycle 5)

- The author's Stata code was read before the lock (D-010).
- The estimated variance between countries is zero in all seven columns, so the random-effects model equals pooled OLS (Ordinary Least Squares). The paper's table note says "panel OLS".
- Conventional standard errors use normal p-values, as xtreg, re does. Clustered random-effects results use the factor G/(G-1). Country-effects results count country effects as nested in the clusters; linearmodels counts them and gives 0.0739 against our 0.0732 for P4.
- The added number in the log, 25.29964, was recovered from exp(inf_ln) - inf_imp, which is constant to rounding.
- inf_imp equals consumer price inflation where that exists. Elsewhere it is 0.919 times the GDP (Gross Domestic Product) deflator where the file has one (978 rows, 795 of them in the sample). For 250 sample rows there is no deflator, so their origin is unknown. The first version of this note said the rule was unknown; the audit found it.
- Polity scores in the file are the original plus 11. Checked against known scores of Saudi Arabia (1), Norway (21) and India (19 and 20). Four zeros set to missing.
- Online Appendix 7 (no lagged inflation) could not be opened. Our P2 numbers are not compared with it.
- Added after the lock: the conversion "10% inflation, typical reform", which is arithmetic on P7 and the median rise in the score (0.165), the count of filled-in values, and the shares of countries whose score rose and whose inflation fell between two decades (two_decades.csv). These are in 05_added_later.py, with two regressions that the audit asked for on measured consumer prices (leave one country out; bounded measure).
- The audit's bootstrap p-value for the consumer price version of P4 is 0.054. It is in the audit file, not in our code.
- Unit of analysis: PROTOCOL covers national time series for monetary papers and project data across countries. It does not name a panel of countries. This paper is accepted because it is a monetary paper with 186 countries, well above the 40 asked of cross-country project data. See D-055.

## Grade
Exact, by the rule in PROTOCOL section 4 (-0.1275 against -0.127). Given by Claude, not confirmed by a person.
