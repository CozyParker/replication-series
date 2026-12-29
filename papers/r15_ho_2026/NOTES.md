# Notes: r15_ho_2026 (cycle 9)

- The journal's page and three free copies could not be read by our tools. The final text was read in the package (code/recompile/*.tex). The finished tables are not in the package, so the planned comparison uses numbers printed in the text.
- Found by the audit: the journal version is on the first author's page, https://lisayzho.github.io/pdf/bringing_work_home.pdf, readable through a web tool. We read its Table III on 30 December 2026: 12 effects and 12 standard errors equal ours at two decimals; 1,524, 1,049 and 475 women; means 0.42, 0.37, 0.51. The end of the article and its online appendix were not read.
- Table numbers: the locked files say Table II, the number in the package's text. In the journal version it is Table III, because the table of research questions is numbered. Work performance is in Tables IV and V.
- How to rebuild: unzip the package. In code/build run merge-baseline.R, clean-covariates.R, merge-gateway.R, sample-lasso.R, merge-takeup.R and merge-gatts.R in this order. Then 03_code/01_authors.R (three arguments: the package's code/estimate folder, a private work folder, 04_outputs), then 03_code/run_all.py with R15_SOURCE (the package's data/source) and R15_WORK (the work folder). R 4.4.2, hdm 0.3.2 as the authors ask; fixest 0.14.2 (they ask for 0.14.0) and dplyr 1.2.1 (1.2.0).
- The work folder holds one row per woman. It is not published. No woman's number appears in a public table. data.py reads one from the authors' code: a round 1 offer call entered under the wrong number, which they clear. One woman who answered the last survey got no second offer; the authors leave her out by number, we by the missing offer.
- An upgraded woman counts as fully flexible in round 1, as in the paper.
- A comment in the authors' regs-gateway.R says that the group left out is "equally flexible". The code leaves out the women without a first offer, as the paper says. No effect on any number.
- P10 and P11 were planned. The step from saying yes to starting (05_added_later.py) was added after P10 had shown no change in saying yes.
- "Said yes" follows the authors' variable r2_accept_job: yes in the tracking file, or tasks begun. Women without a record count as no. The authors build this variable and, as far as we found, use it nowhere.
- P7 for the second job "Flex" cannot be run: no step down is possible there.

## Added later (05_added_later.py, added_later.csv)
A1 started, said yes, said yes but did not start, three groups of women; A2 the same with chosen controls, for both first-job groups; A3 new draws of the lot; A4 and A5 plain shares; A6 women who said yes only (not a random group: +16.7, p = 0.001); A7 records; A8 share who began the first job (49% with a step down, 32% in the other group); A9 equality over second jobs; A10 app and other jobs; A11, asked for by the audit: a step down against women with another first job, and any first offer against none.

## Deviations from the locked plan
- The plan asks for the checks with and without the chosen controls (columns 3 and 4). P6 to P8, P10 to P14 and P18 were first run without them only. The audit found this. 03b_checks_with_controls.py adds them, with the controls the lasso chose for all women who had never worked, also in smaller samples. No reading changes.
- The printed standard error of the headline (0.04) was added to 05_comparison.csv after the audit. The plan did not expect to have it.

## Theory source
Bandura and Schunk 1981 was cited in the plan from memory. The audit confirmed it: volume 41, issue 3, pages 586 to 598.

## Grade
Exact, by the rule in PROTOCOL section 4, judged at whole points and two decimals of p as the plan says. Given by Claude, not confirmed by a person.
