# Identification: r17_banerjee_2026

Drafted by Claude on 30 December 2026 and locked before any estimate was run. No person has checked it (D-051). Seen before the lock: the authors' text through a web tool, their code, their result tables (3, 4, A1, A2, A5, A7), and the count of stations by group. No accident number was put beside a treatment group by us.

## Question
Do police checkpoints against drunk driving cut night accidents, and does it matter if they rotate?

## Design
183 police stations in Rajasthan. By lot, within strata (district, national highway, accidents in 2008 to 2010), stations got no checkpoints (62) or checkpoints on 1, 2 or 3 nights a week, from 7 to 10 in the evening: always at the best place, or rotating between three places. Run by the station's own staff or by a team from the police lines. A pilot ran in September and October 2010, the main round from September to November 2011.

## Estimand and equation (from the authors' code)
Night accidents a day in station s, month t = b1 x fixed x (share of days in the checkpoint period or the 90 days after) + b2 x rotating x (same) + c x police-lines team x (same) + station effects + month effects + error. Months that hold the start or the end of a round are split in two rows. Weights: days in the row. Errors clustered by station. January and February 2012 are left out, since night and day were not told apart. Headline: b2. It is the effect of being assigned, not of checkpoints that took place.

## Assumptions
1. The lot was fair, and stations without checkpoints show what would have happened.
2. Accidents were recorded in the same way in all groups, also at night.
3. Checkpoints in one station do not change accidents in others.
4. 183 clusters are enough for the errors.

## Threats
- Night accidents are rare: about one a month for each station. A few stations may carry the result.
- 29% of the assigned checkpoints did not take place (the authors).
- Several outcomes and groups were tested.
- Groups with treatment at two different times are compared in one regression.

## Target and grade
Headline: -0.0116, standard error 0.0038, 4,724 rows, Table 4 column 3. Judged at four decimals. Grades as in PROTOCOL section 4.

## Method
Everything is written again in Python. The station-months are built from the raw daily and monthly files. We do not have Stata.

## Planned checks (each must appear in the write-up)
Significance is judged at 5%, two-sided. "Headline" means b2 in column 3. "Main results" means b1 and b2 for night accidents and night deaths.

| Id | Check |
|---|---|
| P1 | Every coefficient, standard error, count, mean and R-squared in Tables 3, 4, A1, A2 and A5 |
| P2 | Our station-months, from the raw files, against the authors' monthly file |
| P3 | Lot again: 2,000 new draws of the groups among stations within a district and highway group; share of draws with an effect at least as large, for the main results and for Table 3 column 3 |
| P4 | Few-cluster errors: wild cluster bootstrap, 999 draws, for the headline |
| P5 | Without one station at a time; without one district at a time |
| P6 | Balance and trends before: night accidents before the first round by group; and a false treatment, set in the same months one year or half a year earlier where data allow (April to August 2011) |
| P7 | Pilot and main round apart (Table A1), and the main round without stations treated in the pilot |
| P8 | During the round and in the 90 days after, apart; and 60 and 120 days after |
| P9 | Counts: Poisson regression with station and month effects, percent change |
| P10 | No weights; month effects for each district; January and February 2012 for all accidents, day and night together |
| P11 | Hour of the accident (daily file, 2010 and 2011): 7 to 10 in the evening, 10 to midnight, midnight to 5, 5 to 7 in the evening, and the rest. Did accidents move to other hours? |
| P12 | Day and night together, accidents and deaths, for fixed and rotating |
| P13 | Fixed against rotating: the difference, its interval and p |
| P14 | Correction for the four main results (Holm), and for the four outcomes of Table 4, columns 1 to 4 |
| P15 | Size: accidents and deaths avoided for each station and month, for each 100 assigned checkpoints, with intervals; and the smallest change the design could find |

A check that cannot be run is reported as not run, with the reason. Checks are run with fixed and rotating both reported. Looks added after this lock are labelled as added later, whichever way they point.
