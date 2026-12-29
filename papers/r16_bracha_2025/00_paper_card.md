# Paper card: r16_bracha_2025

- Paper: Bracha A, Tang J. Inflation Levels and (In)Attention. Review of Economic Studies 92(3):1564-1594, 2025. https://doi.org/10.1093/restud/rdae063. The journal's text is behind a paywall and was not read. Read: the 2022 working paper through a web tool (Federal Reserve Bank of Boston 22-4, free) and its 2019 forerunner (19-14, "Inflation Thresholds and Inattention"); the authors' code; and all tables in the package, which the authors label as the paper's tables.
- Package: https://doi.org/10.5281/zenodo.10652207 (Zenodo, 59.2 MB, megabytes; CC BY 4.0, Creative Commons Attribution). Stata code, raw survey answers, raw series, tables. The survey answers come from the University of Michigan's Surveys of Consumers. We do not republish them.
- Claim replicated: fewer people say that they do not know what inflation is when inflation is higher. Table 2, column 1: one more point of inflation goes with 0.958 points fewer "don't know" answers (standard error 0.265), 477 months, March 1982 to November 2021.
- Who is counted: people who say that prices will rise at the same rate as now. They are then asked for the rate. If they cannot give one, the authors read that as not knowing the present rate either.
- The authors do not claim that inflation causes the change (2022 working paper).
- Not replicated: Euro area model details beyond Table 2, appendix Tables B and D (news index, expectation models, anchoring), the vector model in Figure E.1.
- Search for earlier replications (30 December 2026, one web search): none found.

## Gates (PROTOCOL sections 2 and 3)
| Gate | Pass | Why |
|---|---|---|
| Theme | yes | monetary policy: how closely people watch the thing that a central bank steers |
| Direction | yes | below zero = fewer people who do not know = better informed |
| Lever | yes | inflation, which a central bank acts on |
| Data access | yes | public, no registration |
| Headline | yes | one coefficient in one table (Table 2, column 1) |
| Reconstructable | yes | raw data, cleaning code and tables in the package |
| Feasibility | yes | Python, laptop |
| Unit of analysis | yes | a monetary paper on a national time series passes (D-023), here the United States; the individual answers are also there. The Euro area columns are secondary; the paper is not chosen for a comparison of countries |
| Size (AUTOMATION) | yes | 59.2 MB, under 400 MB |
