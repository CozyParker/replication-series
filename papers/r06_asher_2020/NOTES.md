# Notes: r06_asher_2020 (cycle 3)

## 2026-12-29 Census test (SHRUG 2.2), run after ratification
Planned test, bandwidth 84, N 16,862, first stage 0.146 (F 129):
| Outcome, share of workers, 2011 | Estimate | Standard error | 95% interval |
|---|---|---|---|
| Farm work, both kinds | +0.037 | 0.034 | -0.030 to 0.103 |
| Cultivators | -0.019 | 0.052 | -0.120 to 0.082 |
| Agricultural labourers | +0.056 | 0.052 | -0.047 to 0.158 |
Placebo on the 2001 farm share: -0.013 (0.030).

Reading: no fall in farm work is visible. The interval leaves out the paper's -0.092. This is not a refutation:
- Counting main workers only gives -0.017 (0.044), and that interval (-0.104 to 0.069) does contain -0.092. The gap depends on whether part-year workers are counted.
- The two sources measure different things: farm share just below the cut-off is 86% in the Census; the paper's control mean in SECC is 47.6%.
- Average time since the road was 3.2 years at the Census, about 4 in the paper.
- Our sample is 16,862 villages, not the paper's 11,432, and leaves out three poverty-census controls.
- Dropping villages within 10 people of the cut-off gives +0.160 (0.052), so the design is sensitive close to the cut-off.
Cultivators against labourers: the signs fit a move from own farm to paid farm work, but both intervals include zero, so no claim.
Follow-ups in 03_census_followup.py were chosen after seeing the planned result: exploratory.

## Open
- Headline done, see below.
- Governance files (DECISIONS, HANDOFF, CYCLES, papers.csv) not yet updated for cycle 3.

## 2026-12-29 Headline, stress tests and theory test (authors' file)
- File pmgsy_working_aer_mainsample.dta, SHA-256 f44e443a75caa6b4d5e952e2f1e0c0bd9245ee233455f2259a01c7fe29398392, 11,432 rows. Downloaded by Varun, openICPSR 109703 V2.
- Headline -0.0917 (0.0430), same N. linearmodels gives the same to 4 decimals. All values: 04_outputs/headline.csv, stress.csv, theory.csv, means_below_cutoff.csv.
- The Census outcome was added to the paper's own sample after the first Census test. This and the SECC code split are exploratory. The version on the paper's sample replaces the first one as the main comparison because it holds villages, roads and method fixed. The first one is also reported in the write-up.
- Baseline roads: the sample keeps villages with no paved road in either app_pr or con00, so 4,525 have one in the other record.
- Not done: bandwidths above 84 and the density test. They need pmgsy_working_aer.dta (1.27 GB), over the transfer limit.
- Grade Exact confirmed by Varun, 2026-12-29 (decision card). Theory result "not supported" ratified on the same card.
