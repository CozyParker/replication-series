# Notes: r20_singh_2024

- **Printed numbers** are those of the author's result tables in the package (Outputs/Tables). The journal's page could not be opened. The author's code notes five observations more than in the paper for one table.
- **Working paper of 2020** has other table numbers (its Table 5 is Table 2, panel B here) and slightly other numbers. We match the package only.
- **Kind of test:** the one after the village rule (`Tablet_a`). The first lot is `Tablet`. 191 schools were moved, but none with a retest, so P4 gives the same numbers. An earlier version of this note said that the first run of P4 had used a wrong column. That was itself wrong: the column holds the first lot. The audit found this (A5).
- **P3** draws groups within blocks and keeps the first lot's numbers per block. It leaves out the village rule.
- **Table D1** needs 11 schools that are not in the school list. Our first version lost them. Now it reads the class file directly.
- **Repeated pupil numbers** in the retest: the first row is kept, as in the author's code.
- **P10** groups pupils by the retest score, which is also part of the gap. Chance in that score pushes the gap up in the lowest third and down in the highest, in both kinds of schools.
- **Data patterns.** Every total in the raw files equals the sum of the single answers, and every answer is 0 or 1.
- **Raw data** are not in the repository. They hold answers of single pupils, and names of blocks and groups. R20_SOURCE names the folder. No school is named in the code or the texts. Counts of schools below five are written as "fewer than 5", also in the output files. The one exception is match.csv, which repeats counts that the author printed.
- **Schools without a district entry:** 11 of 2,443 schools are not in the school list. They have no group and drop out of Table 2, panel A (2,432 schools).
- **Two pupils** are matched to schools that were not drawn for the retest, most likely through wrong numbers. We keep them for the match with the author, and show the result without them.
- **Repeated numbers:** keeping the last row gives 19.59, keeping none 19.78 (audit).
- **Names of groups:** two names occur in two blocks each. The author's file joins them, so there are 282 numbers for 284 groups.
- **Added after the audit:** 08_after_audit.py (A2, A3, A6, B1).
- **Added later:** 05_added.py (single schools: links, distances, likeness of the error within groups) and 06_added2.py (first lot, likeness with the score held equal and within blocks, how many schools are too high or low). Labelled in the write-up.

## Deviations from the locked plan and from the rules
- P4 as an instrument gives nothing new, because no school with a retest was moved.
- P12: the author's own figure compares flagged and other schools in the retest over both kinds of test. We do it for paper schools alone.
- Search for papers: data access, size and licence were recorded for the opened packages only; the other rows are marked unconfirmed in candidates.csv.
