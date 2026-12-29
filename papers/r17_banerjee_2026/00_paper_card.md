# Paper card: r17_banerjee_2026

- Paper: Banerjee A, Duflo E, Jean LM, Keniston D, Singh N. The Efficient Deployment of Police Resources: Theory and New Evidence from a Randomized Drunk Driving Crackdown in India. Forthcoming in Econometrica (Esther Duflo's list of papers, November 2026). Read through a web tool: the authors' version on a page of the Massachusetts Institute of Technology, up to its last tenth, and the list of appendix tables. Also read: a 2013 draft (extracts), the code and the tables in the package. Working paper: National Bureau of Economic Research 26224 (2019).
- Package: https://zenodo.org/records/20935306 (Zenodo, 19.8 MB, megabytes; licence file: CC BY 4.0, Creative Commons Attribution; README: data under CC BY-NC, no commercial use; as shown by Zenodo in a search on 30 December 2026). Stata and Matlab code, data of 183 police stations without names, tables.
- Claim replicated: police checkpoints that rotate between three places cut night accidents. Table 4, column 3: -0.0116 night accidents a day for each police station (standard error 0.0038), 4,724 station-months, 183 stations in Rajasthan, 2010 to 2012. Checkpoints at one fixed place: -0.0027 (0.0039).
- Also matched: Table 3 (all checkpoints together: -0.0069, 0.0034) and the other columns of Table 4.
- Not replicated: the model of how drivers learn and all that is computed from it (Tables 8 and 9, A10 to A13, figures), the counts of drunk drivers and passing vehicles (Tables 5 to 7, A3, A4, A6), prosecution and compliance (A8, A9).
- Earlier replications (30 December 2026, one web search): none found.

## Gates (PROTOCOL sections 2 and 3)
| Gate | Pass | Why |
|---|---|---|
| Theme | yes | development economics: what a poor state can do with few police, and road deaths |
| Direction | yes | below zero = fewer accidents = better |
| Lever | yes | how the police place checkpoints |
| Data access | yes | public, no registration |
| Headline | yes | one coefficient in one table (Table 4, column 3, rotating checkpoints) |
| Reconstructable | yes | daily accident files, the schedule and the cleaning code are in the package |
| Feasibility | yes | Python, laptop |
| Unit of analysis | yes | police station areas, below the district |
| Size (AUTOMATION) | yes | 19.8 MB, under 400 MB |
