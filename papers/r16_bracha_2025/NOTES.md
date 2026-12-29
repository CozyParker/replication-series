# Notes: r16_bracha_2025 (cycle 10)

- Source: Zenodo 10652207, one zip file, md5 28dda9cdae97d9a161cb28a1714d7bf4. The tables used as "printed" are the authors' own result files in output/*.tex. We could not compare them with the journal's pages, which are behind a paywall.
- How to rebuild: unzip the package, set R16_SOURCE to its folder and R16_CPI to the file cpiai.csv of github.com/datasets/cpi-us, and run 03_code/run_all.py. About six minutes. Our copy of the price file was taken on 29 December 2026 (SHA-256, Secure Hash Algorithm, 256-bit: de4082fe05e31e4b37cbda1c23ac923f1001ad27a06e85ed99506da7d1cc48bb).
- Stata's newey with gaps ("force"): months left out count as gaps. Our first version closed the gaps, and the standard errors in Table C.1 did not match.
- Medians: the authors spread answers within each whole number over the whole group first and pick people of one generation after that. Our first version did it the other way round, and Table C.2 did not match.
- Medians, exact ties: the weights add up to exactly half in many months. Stata then averages two values, unless rounding of the weights tips the balance. We set the tolerance (5 parts in a billion) so that all months equal the authors' file. It matters in four months.
- Driscoll-Kraay errors: the authors' command uses no small-sample factor. We found this by matching their printed errors.
- "Don't know": code 96 (up, does not know how much). People whose answer is missing count as knowing, as in the authors' code.
- The prices in the package are seasonally adjusted; those from 1913 are not. The two 12-month rates differ by at most 0.27 points from 1982 on.
- T1 uses the 12-month rates ending in the month of the interview and every 12 months before that, back to birth.
- Seen by the lock: the authors' result tables, so the main numbers were known. Not seen: any test with a trend, by period, or on inflation lived through.

## Added later (04_added_later.py, added_later.csv)
A1 trends, changes, longer lags, cautious errors and year effects for the Euro area; A2 trends with single answers (straight -0.44, p = 0.12; curved 0.00, p = 1.00); A3 one step in 1993; A4 plain shares by decade; A5 all people with trends and from 2002; A6 inflation now and lived through side by side; A7 harder versions of the theory test; A8 plain shares by generation, ages 40 to 64: 2000 to 2009 born 1936 to 1955 12.0%, born 1956 to 1970 10.4%; 2010 to 2021 9.5%, 10.6% and, born 1971 to 1981, 11.2%. The first pair goes against the theory, the second fits it.

## Added after the audit (06_after_audit.py, after_audit.csv)
B1 more periods, with the two tests of the 2022 working paper that the package no longer prints (years up to 2007: -1.27, standard error 0.50; without inflation above 5%: -0.91, 0.35); B2 only points of inflation above 3% or 4%; B3 one step in every January from 1985 to 2005; B4 the monthly average of inflation lived through; B5 false price histories for T1 and T2; B6 size of the group as a control; B7 the difference in T5; B8 Euro area by half, by shifts, without single countries with clustered errors, and mean shares. Our numbers differ a little from the audit's in B5 (54 and 27 histories against 52 and 26) and B7 (-2.05 against -2.0), because of small differences in the samples and errors.
The audit's report rests on extracts of the 2022 working paper. We read the same passages again through the web tool: section IV (periods, up to 2007, inflation above 5%), footnotes 13, 14 and 17 (size and make-up of the group), and section II.B (no causal claim).

## Deviations from the locked plan
- P14 names "plain country and month clustering": done as two-way clustering.
- P8 was run for all named periods. Nothing was left out.

## Grade
Exact, by the rule in PROTOCOL section 4, judged at the printed digits. Given by Claude, not confirmed by a person.
