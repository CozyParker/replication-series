# Write-up: r22_bauer_2022

Drafted by Claude, 30 December 2026.

## Do meetings of the Federal Reserve calm the markets? A replication

**Paper:** Bauer, M. D., Lakdawala, A. and Mueller, P., "Market-Based Monetary Policy Uncertainty", Economic Journal 132(644), 1290-1308, 2022. We read the accepted manuscript (University of Warwick) and the working paper (Federal Reserve Bank of San Francisco, 2019-12) through a web tool, both without part of the appendix. The journal's own page is closed to us.

### The idea
A central bank moves markets by what it does with the interest rate today. The paper says that it also moves them in a second way: a meeting makes the future of interest rates more certain or less certain. When people are less certain, they ask for more pay to lend for ten years, and shares fall.

### Method
The Federal Reserve is the central bank of the United States. The paper takes 197 of its scheduled meetings, from January 1994 to September 2020, without the crisis months July 2007 to June 2009. For each meeting day it measures three things:

- **Uncertainty:** how widely short-term rates a year ahead could spread, read from the prices of options (contracts that pay out if rates move). It is counted in percentage points.
- **The surprise:** how far the expected path of rates moved that day.
- **Market prices:** yields of government bonds, shares, the dollar, and the VIX (an index of how much share prices are expected to swing).

Our main number says how the 10-year yield moves with uncertainty, with the surprise held equal. We built all numbers again in Python. We rebuilt the list of meetings, the changes in uncertainty and the changes of the VIX from the daily files, and they equal those that the authors use. The uncertainty series itself, the surprise and the yields are given in the package. The option prices are not, so we could not rebuild that step.

### Result against the paper
| Change in the price for one percentage point more uncertainty | Paper | Ours | Meetings |
|---|---|---|---|
| **10-year yield, percentage points (headline)** | **0.68 (t = 2.82)** | **0.68 (t = 2.82)** | **197** |
| 5-year yield, percentage points | 0.60 (t = 2.76) | 0.60 (t = 2.76) | 197 |
| 10-year yield, protected from inflation | 0.72 (t = 3.13) | 0.72 (t = 3.13) | 157 |
| S&P 500 shares, percent | -8.66 (t = -1.75) | -8.66 (t = -1.75) | 197 |
| VIX, points | 22.06 (t = 1.73) | 22.06 (t = 1.73) | 197 |
| Dollar index, percent | 3.66 (t = 1.94) | 3.66 (t = 1.94) | 195 |

A t-statistic is the number divided by its standard error; beyond about 2 a result is called clear. The grade is Exact. That word describes the match, not how strong the result is.

We compared 162 numbers of Tables 2, 3, 4 and D.1. All are the same at the printed digits. (One count of days first differed by one, 6,033 for us and 6,032 in the paper. The audit found why: the authors' code leaves out the last day, 30 September 2020.) For the dollar, the working paper prints older numbers (4.30 and not 3.66, for example). Ours match the accepted manuscript. We found that only after our first run, when 13 of the 15 dollar numbers did not match the working paper.

We did not replicate Table 1, the figures, and Tables A.1, B.1, C.1 to C.3, D.2 to D.5 and E.1 to F.1.

**What it means.** Uncertainty fell at 160 of the 197 meetings, on average by 0.016 percentage points. By our main number, that takes 1.1 hundredths of a percentage point off the 10-year yield (interval 0.3 to 1.9). A typical change in uncertainty (one standard deviation, 0.025) goes with 1.7 hundredths (0.5 to 2.9). These are small steps, spread over many meetings. The surprise alone explains 27% of the movement of the 10-year yield on these days; uncertainty adds 6 points.

| Typical change in uncertainty (0.025) goes with | Estimate | 95% interval | Added to the share explained |
|---|---|---|---|
| 5-year yield, hundredths of a point | +1.5 | 0.4 to 2.6 | 4 points |
| 10-year yield, hundredths of a point | +1.7 | 0.5 to 2.9 | 6 points |
| 10-year yield, protected from inflation | +1.8 | 0.7 to 3.0 | 6 points |
| S&P 500 shares, percent | -0.22 | -0.47 to +0.03 | 4 points |
| VIX, points | +0.56 | -0.08 to +1.19 | 11 points |
| Dollar index, percent | +0.09 | -0.00 to +0.19 | 2 points |

The average fall at a meeting (0.016) goes with 1.0, 1.1 and 1.2 hundredths less in the three yields, 0.14% more in shares, 0.35 points less in the VIX and 0.06% less in the dollar.

We searched for an earlier replication by another team and found none.

### How sure can we be?
**What holds: long-term yields**

- **Other standard errors:** p = 0.011 with a stricter form (HC3), 0.006 with links between meetings allowed.
- **Chance:** we shuffled the uncertainty changes among the meetings 9,999 times, with the surprise held. p = 0.007.
- **No single meeting carries it.** Leaving out one at a time gives 0.54 to 0.84, always with p of 0.02 or less.
- **Extreme days:** with the uncertainty change cut at its 5th and 95th percentile 0.77 (p = 0.003), with a median regression 0.69 (p < 0.001), without the eight days of the paper's Table 3 that are in the sample 0.63 (p = 0.006).
- **Surprise held in other ways:** 0.69 with its square, 0.53 with two surprises (today's rate and the later path), 0.79 with the level of uncertainty of the day before. All clear.
- **Six outcomes at once:** with the Holm correction the three yields stay clear (p = 0.01 to 0.03). Shares, VIX and dollar do not (p = 0.16).
- **All 229 announcements,** with the crisis and unscheduled ones: 0.87 (p < 0.001). The 5-year yield, shares, VIX and dollar are clear there too. The authors write that adding these days has no material effect on their results. In our numbers the yield goes from 0.68 to 0.87 and shares from -8.7 to -14.4. (The surprise here is the authors' second series, made for all announcements.)

**What weakens it**

- Without the 15 meetings with the largest changes (10 falls, 5 rises) it is 0.47 and just not clear (p = 0.06).
- Before July 2007 it is 0.47 (p = 0.06), after June 2009 it is 1.14 (p < 0.001). The difference is not clear (p = 0.11).
- Without the years with rates near zero it is 0.35 and not clear (p = 0.12, 141 meetings). The authors say in their introduction that this channel seems especially strong when rates are held near zero. So this fits what they say. It also means that the finding is less sure for normal times.

**One day carries much of the share result.** On 9 August 2011 the Federal Reserve said that rates would likely stay near zero until at least mid-2013. Uncertainty fell more than at any other of the 197 meetings, and shares rose by 4.7%, also the largest rise at any of them. But shares had fallen by about 7% the day before, just after the United States lost its top credit rating. So part of the rise may be a rebound, and not the Federal Reserve. The authors use this same day as an example for yields: they put about half of the fall in the 10-year yields down to lower uncertainty. Our numbers give the same (46% for the usual yield, 55% for the one protected from inflation).

| Per percentage point of uncertainty | All 197 meetings | Without 9 August 2011 |
|---|---|---|
| S&P 500 shares, percent | -8.7 (p = 0.08) | -3.8 (p = 0.20) |
| VIX, points | 22.1 (p = 0.09) | 7.8 (p = 0.02) |
| Dollar index, percent | 3.7 (p = 0.05) | 2.3 (p = 0.17) |
| 10-year yield, percentage points | 0.68 (p = 0.005) | 0.54 (p = 0.02) |

The rows on shares and on the 10-year yield were planned; the VIX and the dollar are looks added later. No other meeting moves the share number by more than about 1.1.

- The authors' own share result is clearer when the level of uncertainty and its product with the surprise are held too: -10.88 (t = -2.16). We match that. Without the one day it is -5.7 (p = 0.07; added later).
- The authors say in their introduction that their results hold without influential observations. We did not find these results in the part of the text that we could read. For yields we agree. For shares, the direction stays and the size falls by more than half.
- The link to shares is not made by this one day alone. In all 229 announcements it is -14.4 (p = 0.002), and without the day -12.2 (p = 0.007; added later). On ordinary days it is there too, see below.

**The other planned checks on shares,** on the 197 meetings with the surprise held. None of them makes the number clear.

| Check | Shares, percent | p |
|---|---|---|
| HC3 errors | -8.7 | 0.12 |
| Newey-West errors | -8.7 | 0.10 |
| 9,999 shuffles | | 0.09 |
| Without the 8 days of Table 3 | -3.0 | 0.45 |
| Without the 15 largest changes | -6.0 | 0.17 |
| Cut at the 5th and 95th percentile | -7.0 | 0.14 |
| Median regression | -5.3 | 0.13 |
| Square of the surprise held | -9.2 | 0.08 |
| Two surprises held | -8.5 | 0.09 |
| Level of uncertainty held | -9.4 | 0.08 |
| Before July 2007 | -3.7 | 0.29 |
| After June 2009 | -17.6 | 0.08 |
| Late minus early | -13.9 | 0.18 |
| Without the years near zero | -4.2 | 0.19 |
| After June 2009, without 9 August 2011 (added later) | -1.1 | 0.88 |

**Is it special to these meetings?** Not clearly. On 6,513 ordinary days uncertainty and markets move together in the same way: yields up, shares down, VIX and dollar up, all with p below 0.001. The package has no surprise for ordinary days, so our planned comparison had to be changed:

| 10-year yield, per percentage point of uncertainty | Meetings | Ordinary days | Difference |
|---|---|---|---|
| Surprise left out on both | 1.13 | 0.75 | 0.38 (p = 0.08) |
| Change of the 2-year yield held equal (added later) | 0.42 | 0.22 | 0.20 (p = 0.30) |

In the first form the link is clearly stronger at meetings for the 5-year yield and the dollar (both p = 0.01), and not for shares (p = 0.17) or the VIX (p = 0.29). All five numbers are larger at meetings in this form. For shares it is -10.9 at meetings (p = 0.006) and -5.4 on ordinary days (p < 0.001). In the second form no difference is clear; but the 2-year yield may itself move with uncertainty, so holding it equal can take away part of the link. So the link looks like a general feature of these markets, perhaps stronger at meetings. This is our question. The authors, in the text that we could read, do not claim that prices react in another way on ordinary days. What is special about meetings is that uncertainty falls on average: by 0.016, against no clear change on ordinary days. The paper shows that, and we match it (Table 2).

### Is fright stronger than relief?
Our idea, written down before the results: when a meeting makes the future less certain, markets fall; when it makes the future clearer, they rise, but by less for a step of the same size. The source of the idea is Kahneman and Tversky (1979), whose text we did not read; the step to central bank meetings is ours.

**By our rule: Not supported.** For shares, a rise in uncertainty and an equal fall count about the same: -7.4 and -8.8 (difference 1.4, interval -25 to +28, p = 0.92). With only 37 rises the test is weak. On 6,505 ordinary days, where the test is much sharper, there is no clear difference either (-2.1, interval -6.8 to +2.7, p = 0.40).
For yields the picture leans towards the idea at meetings: 1.75 for a rise and 0.53 for a fall in the 10-year yield (p = 0.08), and 1.64 against 0.45 in the 5-year yield (p = 0.05, just not clear). On ordinary days nothing is left of that. Details in 07_theory.md.

### Limits

- Uncertainty and prices are measured over the same day. We see that they move together. That does not prove which one moves the other. This caution is ours. The authors write of effects of uncertainty on prices, explain them by the pay that investors ask for risk, and leave a full account to later work.
- The measure is tied to the level of rates. Near zero, rates have less room to move.
- The measure mixes uncertainty and what investors pay for protection from it. The authors say so.
- We take the uncertainty series and the surprise as given.
- One country, one central bank, until September 2020.

### More looks added later

- Without 9 August 2011: 5-year yield 0.47 (p = 0.02), 10-year yield protected from inflation 0.55 (p = 0.02).
- All 229 announcements without that day: 10-year yield 0.81 (p = 0.001), VIX 21.8 (p < 0.001).
- Ordinary days without July 2007 to June 2009: 10-year yield 0.90, shares -6.0, VIX 11.5 (all p < 0.001).

### Files and sources
Code in 03_code, plan in 01_identification.md and 07_theory_plan.md (locked before any estimate), all matches in 05_comparison.csv. Data: the authors' package, https://zenodo.org/records/5566246, CC BY 4.0 (Creative Commons Attribution). The data themselves are not in our files. What was reported on the day: https://www.cbsnews.com/news/stocks-sink-then-soar-after-fed-statement/

Claude, an AI (artificial intelligence) model, wrote the code and drafted this text. No person has checked the numbers.
