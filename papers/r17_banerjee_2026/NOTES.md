# Notes: r17_banerjee_2026 (cycle 11)

- Source: Zenodo 20935306, one zip file of 19.8 MB (megabytes), SHA-256 (Secure Hash Algorithm, 256-bit) ea2a78be..., CC BY 4.0 by its licence file, CC BY-NC for the data by its README file; treated as non-commercial. The tables used as "printed" are the authors' own result files in the package. We compared the main ones with the text of the authors' version; not every number.
- The authors' version was read through a web tool that stops after 100,000 of 109,580 characters. The end, with appendix tables, was not read there. Those tables are in the package.
- How to rebuild: unzip, set R17_SOURCE to the folder Replication_package, run 03_code/run_all.py. About three minutes.
- Station-months: a month that holds the start or the end of a checkpoint period or of the 90 days after is split. All 5,090 rows equal the authors' file.
- "Night" is the day or night mark that is already in the package's daily and monthly files. The code that made it from the police records is not in the package. On days with one accident, the share marked as night is 79% at hour 19, 94% at hour 20, 62% at hour 0, 60% at hour 1 and 29% at hour 18. The hour is not known for 383 such days.
- January and February 2012: night and day not told apart, so they are left out of all night results, as in the paper.
- One station (district 4, fixed group) has no accident file for 2010 and 2011. The authors' sums turn its months from September 2010 to January 2011 and September to December 2011 into zeros. Its other months are left out, and one accident in December 2011 is set by hand. We kept that for the match.
- Table A5, second part: the own effect of rotating checkpoints is not in the regression. Kept for the match.
- P3 and T8: new draws within groups of district and highway. The authors also used past accidents for the strata; those strata are not in the package.
- P13 and P15 use the regression of the headline. "For each 100 planned checkpoints" divides the total change over all treated station-days by the number of assigned checkpoints.
- Seen by the lock: the authors' text, code and result tables, so the main numbers were known. Not seen: any test by past accidents, new draws, hours, percent or later months.

## Added later (05_added_later.py, added_later.csv)
A1 the groups by period, against April to August 2011; A2 one side only as the comparison; A3 one number for each station; A4 without the station with missing files; A5 neighbours with both own effects (18 numbers, one with p below 0.05: day accidents, fixed within 10 kilometres, +0.0061, p = 0.019); A6 a false start for the theory test; A7 percent by third, and for all checkpoints together; A8 accidents avoided for each third; A9 the 90 days after, pilot and main round apart (deaths too: fixed after the pilot -0.0084, p = 0.013); A10 night by the recorded hour, 2010 and 2011: 7 to 5 rotating -0.0073 (p = 0.032), 6 to 6 -0.0084 (p = 0.026), 5 to midnight -0.0097 (p = 0.020), fixed not clear in any.
In A1 some numbers for fixed checkpoints are above zero: night deaths November 2010 to January 2011 +0.0088 (p = 0.004) and night accidents June to October 2012 +0.0099 (p = 0.048), against April to August 2011. These months were low for fixed checkpoints, as the false start also shows.

## Added after the audit (05b_after_audit.py, after_audit.csv)
B1 number of stations in each group; B4 theory test with past accidents of 2008 and 2009 only; B5 the two kinds of teams and the average over both; B8 night by the hour and by sunset for the same months, the gap to the mark, and the mark at hour 18 by month; B9 accidents by day in the months with hours.

## Deviations from the locked plan
- P3 and T8: draws are also within the pilot group (stations drawn for the pilot or not), so that each station can take the whole path of another one. The plan named only district and highway.
- P4: the first run had 999 draws and gave none as large, which was an accident of the random numbers (audit A3). Now 9,999 draws, p = 0.003.
- The plan says that 62 stations had no checkpoints in the main round. It is 60 (audit A1).
- The plan says that 29% of the checkpoints did not take place. The paper says that data on this are missing for 29%. Of those visited, 63% took place (audit A2).
- The theory plan calls past accidents of 2008 to 2010 a measure from before. 2010 holds the pilot and months of the outcome (audit A4).
- P6: one station has no accident data before 2012, so 182 stations are compared for accidents.
- P10: the check with January and February 2012 covers accidents and deaths.

## Grade
Exact, by the rule in PROTOCOL section 4, judged at the printed digits. Given by Claude, not confirmed by a person.
