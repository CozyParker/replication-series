# Notes: r22_bauer_2022

- **Printed numbers** were read through a web tool. The layout of the table was scrambled in the first reading (working paper). The accepted manuscript, read later, gives the same numbers in the same places, but for the dollar.
- **Accepted manuscript:** https://wrap.warwick.ac.uk/164200 (University of Warwick). The printed page of the journal was not seen.
- **Which numbers are from where:** Tables 2, 3, 4 and D.1 from the accepted manuscript. Table D.1 is the same in the working paper (audit).
- **6,032 or 6,033 ordinary days:** the authors' code leaves out the last day of its range, 30 September 2020 (MATLAB's default for timerange). Found by the audit; our code now does the same.
- **Inputs rebuilt:** the list of 197 meetings, the uncertainty change (largest gap below 0.00000001) and the VIX change are equal to those in the authors' regression file. The policy surprise and the yields are given.
- **Shares** are in the package as changes in logs. 4.63 on 9 August 2011 is 4.7%; -6.90 on 8 August is -6.7%.
- **Ordinary days** are all trading days without any announcement of the Federal Reserve, crisis months included; without them see 04_added.py.
- **Licence:** CC BY 4.0 (Creative Commons Attribution), by the Zenodo record. We publish no data, only results.
- R22_SOURCE names the folder "data" of the package.

## Deviations from the locked plan and from the rules
- P8 and T3: no surprise exists for ordinary days. Run without it on both kinds of day; added later, with the 2-year yield held equal.
- P1: the source for Tables 2 to 4 is the accepted manuscript, because the working paper has older dollar numbers.
- P9: the surprise is the authors' second series, made with the crisis and unscheduled meetings. On the 197 days it equals the first almost fully (correlation 0.9996).
- 06_writeup.md was edited once during the first audit (one phrase on 9 August 2011).
- The plan said that 0.68 comes from the working paper; both print it.
- The search recorded access and size only for c181 and c190; the others are marked unconfirmed in candidates.csv.
