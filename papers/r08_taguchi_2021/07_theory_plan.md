# Test plan for the theory file, fixed before any regression was run
Written by Claude, 2026-12-28. Only sample counts, and the coverage and range of the credit variable, had been looked at.

## Theory
Development banks replace local credit (theory 3, D-043). A development bank fills a gap that local lenders leave. Its support should therefore go with a larger size gap where local credit is thin, and a smaller one where it is deep.

## Variables
- Local credit: domestic credit to the private sector, percent of GDP (Gross Domestic Product), World Bank series FS.AST.PRVT.GD.ZS, one year before the project. Unit: 10 points, centred on its mean. Values above 300 percent are treated as errors and dropped.
- Outcome: total investment, US$ million. Support and controls as in the replication.

## Sample
One row per project (country and project name, earliest year), investment of at least US$1 million. The all-rows sample is reported beside it.

## Tests
| Number | Test | Prediction |
|---|---|---|
| T1, main | PPML (Poisson Pseudo Maximum Likelihood) on dollars: support x credit | negative, p below 0.05 |
| T2 | T1 with country fixed effects | negative, p below 0.05 |
| T3 | OLS (Ordinary Least Squares) on logs: support x credit | negative |
| T4 | Support gap in the lower and upper half of credit (split at the project median) | larger in the lower half |
| T5 | T1 dropping each country in turn, and without China | sign stays negative |
Standard errors are clustered by country throughout.

## Decision rule
- Supported: T1 and T2 both pass, and T1 stays negative whichever country is dropped.
- Partly supported: only one of T1 and T2 passes, or both pass but T1 changes sign when one country is dropped.
- Not supported: neither passes.

## Rival
Selection by size: banks back large projects everywhere, whatever the state of local credit. It predicts a support gap that does not vary with credit.
