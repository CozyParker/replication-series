# Identification: r22_bauer_2022

Drafted by Claude on 30 December 2026 and locked before any estimate was run. No person has checked it (D-051). Seen before the lock: the working paper through a web tool, with its Tables 2, 3, 4 and D.1; an older version with samples before and after the crisis of 2007 to 2009; the authors' code; column names; and the spread of the uncertainty change (197 meetings: 160 falls, 37 rises, mean -0.016, from -0.137 to +0.052), its correlation with the policy surprise (0.52) and missing values. No market outcome was put beside the uncertainty change by us.

## Question
When a meeting of the Federal Reserve makes the future of short-term interest rates less or more certain, do long-term rates, shares and the dollar move with it, beyond the policy surprise?

## Design
Event study. 197 scheduled meetings of the Federal Open Market Committee (the Federal Reserve's rate-setting group), January 1994 to September 2020, without July 2007 to June 2009. For each meeting day: the change over the day in each market price, the policy surprise (from futures on short-term rates), and the change in uncertainty (the spread of the three-month rate one year ahead that option prices imply, in percentage points).

## Estimand and equation (from the authors' code)
Change in price = a + b Surprise + c Change in uncertainty + error. Second column of each block in Table 4. Robust standard errors (HC0, White). Headline: c for the 10-year Treasury yield. Third column: adds the uncertainty level of the day before and its product with the surprise.

## Assumptions
1. On meeting days the news that moves markets is mostly the meeting.
2. The policy surprise is measured well enough that the uncertainty change does not stand in for it.
3. Uncertainty moves prices, and not the other way round.

## Threats
- Uncertainty and prices are measured over the same day. The estimate is a link, not a proven cause. The authors say that a full account is beyond their scope.
- The measure is tied to the level of rates: when rates fall towards zero, there is less room for them to move, so uncertainty falls too.
- Both the surprise and the uncertainty change come from the same futures and options, and are correlated at 0.52.
- A few meetings have very large changes. With 197 meetings, single days can carry a result.
- The measure mixes uncertainty and what investors pay to be protected from it.
- Four of five changes are falls, so there is little to learn from rises.

## Target and grade
Headline: 0.68, t-statistic 2.82 (standard error about 0.24), 197 meetings. The printed numbers are those of the latest working paper; the journal's numbers may differ. Grades as in PROTOCOL section 4.

## Method
Everything is written again in Python from the package's data files. We have neither Matlab nor the option prices.

## Planned checks (each must appear in the write-up)
Significance is judged at 5%, two-sided.

| Id | Check |
|---|---|
| P1 | Numbers of the working paper: Tables 2, 3, 4 and D.1; those that cannot be rebuilt are named |
| P2 | Rebuild the inputs: uncertainty changes from the daily series, the change of the VIX from the exchange's files, the list of meetings from the dates file; compare with the authors' regression file |
| P3 | Other standard errors: HC3, and errors that allow for links over time (Newey-West, 4 meetings) |
| P4 | Single days: leave out each meeting in turn; leave out the ten largest falls and five largest rises that are in the sample; cut the uncertainty change at its 5th and 95th percentile; median regression |
| P5 | Lot: 9,999 random reorderings of the uncertainty change among meetings, with the surprise held |
| P6 | Policy surprise held more flexibly: its square; two surprises (today's rate, later path) instead of one; the level of uncertainty the day before |
| P7 | Time: before July 2007 and after June 2009, with a test of the difference; without the years with rates near zero (December 2008 to December 2015, and from March 2020) |
| P8 | Ordinary days: the same regression on all days without a meeting; is the link special to meetings? Test of the difference |
| P9 | With unscheduled meetings and the crisis back in, where the data allow |
| P10 | Holm correction over the six market outcomes, second column |
| P11 | Size: effect of a typical (one standard deviation) change and of the average fall at a meeting, in hundredths of a percentage point, with intervals; share of variation that uncertainty adds |

A check that cannot be run is reported as not run, with the reason. Looks added after this lock are labelled as added later, whichever way they point.
