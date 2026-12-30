# Paper card: r22_bauer_2022

- Paper: Bauer MD, Lakdawala A, Mueller P. Market-Based Monetary Policy Uncertainty. Economic Journal 132(644), 1290-1308, 2022. The journal's page is closed to us. Read through a web tool, both up to part of the appendix: the working paper 2019-12 of the Federal Reserve Bank of San Francisco in its latest version (data to September 2020), and, after the first run, the accepted manuscript at the University of Warwick (record 164200). An older version (CESifo working paper 7621, data to 2017) was also seen.
- Package: https://zenodo.org/records/5566246 (Zenodo, 4.9 MB, megabytes; CC BY 4.0, Creative Commons Attribution, by its Zenodo record; we publish no data). Matlab and R code, daily data, some tables.
- Claim replicated: when a meeting of the Federal Reserve lowers uncertainty about future interest rates, long-term rates fall with it, beyond the effect of the policy surprise itself. Table 4, 10-year Treasury yield, second column: 0.68 (t-statistic 2.82) for a change of one percentage point in uncertainty, 197 meetings, January 1994 to September 2020.
- Also matched: the rest of Table 4 (5-year and 10-year yields, inflation-protected 10-year yield, S&P 500 share index, VIX index of expected share price swings, dollar index), Table 2, Table 3 and Table D.1.
- Not replicated: how the uncertainty measure is built from option prices (the prices belong to the exchange and are not in the package); Table 1; Tables A.1, B.1, C.1 to C.3, D.2 to D.5 and E.1 to F.1; the figures. We take the daily uncertainty series as given.
- Earlier replications (30 December 2026, web searches for this card): none found.

## Gates (PROTOCOL sections 2 and 3)
| Gate | Pass | Why |
|---|---|---|
| Theme | yes | monetary policy: what announcements of the central bank do to markets |
| Direction | yes | above zero = more uncertainty goes with higher long-term borrowing costs = worse for borrowers |
| Lever | yes | how the central bank speaks about future rates |
| Data access | yes | public, no registration |
| Headline | yes | one coefficient in one table (Table 4, 10-year yield, second column) |
| Reconstructable | yes | daily data, meeting dates and code are in the package; the uncertainty series itself is given, not raw |
| Feasibility | yes | Python, laptop |
| Unit of analysis | yes | national time series, allowed for monetary papers (D-023) |
| Size (AUTOMATION) | yes | 4.9 MB, under 400 MB |
