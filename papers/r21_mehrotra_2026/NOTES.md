# Notes: r21_mehrotra_2026

- **Printed numbers** were read through a web tool, because our tools cannot open the PDF (Portable Document Format) file of the article. The rows that differ were read a second time with the same result.
- **Last digits.** Many of the 23 numbers that differ by one in the last digit fit cutting (0.636 printed as 0.63) or raising (0.0948 as 0.10). The code of the package gives the same values as ours for the headline in a second software (statsmodels). We do not have Stata.
- **Table 3, panel C, columns 5 and 6:** two signs differ (-0.02 and 0.24 against +0.02 and -0.24). Both are not clear. We do not know the reason.
- **Rounds coded 1 and 2** in the pooled regressions, see the write-up.
- **Share returned** exists only where something was sent. It equals the receiver's own plan for that amount, in all rows.
- **Round 2: 5 of 472 rows** where sent plus kept is not 50. Tested without them.
- **Traits:** 471 of 472 answered the question on trust, so N is 471 where traits are used, as in the article.
- **Sender against himself or herself:** the first version counted the 472 dummies as parameters. That made the standard error too large (1.51, now 1.06). Found by the audit.
- **Never shown:** answers or averages of a single receiver or sender, castes, villages. R21_SOURCE names the folder of the data.
- **Added later:** 04_added.py (A1 to A13), and 06_random_p.py after the audit. All are named in the write-up and labelled there.

## Deviations from the locked plan and from the rules
- P1: the comparison with the author's p-values from random draws was forgotten at first, and run after the audit (06_random_p.py).
- P4: one trait held by fewer than five people is used in the regressions but not shown (audit).
- The plan names caste as something that a name may tell. The article says that only first names were told, to keep caste hidden. The write-up says so.
- P4: the planned joint test uses robust errors and is not reliable here, because some traits have very few people. New lots over the names were added.
- T5: groups under 30 people were not run. The plan did not name that limit.
- P3: averages of single names are not shown, because each is one villager.
- The search recorded access, size and licence only for the opened packages; the others are marked unconfirmed in candidates.csv.
- A first choice for this cycle (Galasso and Profeta 2024) was dropped before any estimate, because its result tables cannot be read.
