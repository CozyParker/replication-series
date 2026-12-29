# Identification: r10_garriga_2025

Drafted by Claude on 29 December 2026 and locked before any regression was run. No person has checked it (D-051). Seen before the lock: the paper's published Table 2, the author's code, and the data file's variable names, counts, summary statistics and highest and lowest inflation values. The sample rule was also counted: it gives 7,726 rows and 186 countries, as published.

## Question
Do countries whose laws give the central bank more independence have lower inflation in the following year?

## Estimand
The average difference in logged inflation between country-years with the lowest and highest possible legal independence score (0 to 1), given last year's logged inflation. It is an association. The author does not claim more.

## Equation (from the author's code)
inf_ln(c,t) = a + b * CBI(c,t-1) + r * inf_ln(c,t-1) + u(c) + e(c,t). CBI is the index of legal central bank independence. Random country effects, estimated by GLS (Generalised Least Squares) with the Swamy and Arora variance components, conventional standard errors. The paper calls this panel OLS (Ordinary Least Squares).

## Assumptions for a causal reading
1. Countries that made their central banks independent do not differ from others in ways that also lower inflation.
2. Reforms do not come at times when inflation was about to fall anyway, at home or worldwide.
3. The random country effect is unrelated to independence and to last year's inflation. A lagged outcome breaks this in general.

## Threats
- World trends: independence rose and inflation fell almost everywhere after about 1990. The paper's model has no year effects.
- Standard errors treat years within a country as separate evidence.
- The log. The outcome equals ln(inflation + 25.29964), a shift just above the lowest value in the file. We found this from the summary statistics. So the lowest observation, Iraq in 1981 (-25.3%, from a filled-in series), gets -11.63 while the average is 3.55. One row may matter a great deal.
- Filled-in inflation: where consumer price inflation is missing, the file uses a value derived from another series, the GDP (Gross Domestic Product) deflator.
- Legal independence is not independence in practice.

## Target and grade
Headline: Table 2 column 1, -0.127 (0.021), N 7,726. Grades as in PROTOCOL section 4.

## Planned checks (each must appear in the write-up)
D is a standard bounded measure of inflation: 100 x inflation / (100 + inflation), inflation in percent. It keeps hyperinflation from dominating and needs no shift.

| Id | Check |
|---|---|
| P1 | Table 2 columns 2 to 7 |
| P2 | Without last year's inflation: random effects, and country effects |
| P3 | Headline with standard errors clustered by country |
| P4 | Country effects and year effects together, last year's inflation kept, clustered by country. This is the main stress test |
| P5 | P4 without last year's inflation |
| P6 | Headline and P4 without the rows that use Iraq 1981, as outcome or as last year's value |
| P7 | Headline and P4 with D as the outcome and D last year as control |
| P8 | Headline and P4 with consumer price inflation only, no filled-in values |
| P9 | Headline and P4 without one country at a time: range of b, and countries whose removal changes significance at 5% |
| P10 | Headline and P4 without rows where inflation this year or last year is above 100% |
| P11 | P4 in three periods: 1971 to 1989, 1990 to 2007, 2008 to 2022 |
| P12 | Headline and P4 without the countries that the file marks as OECD (Organisation for Economic Co-operation and Development) |
| P13 | The year effects alone: headline plus year effects, random country effects kept, clustered |
| P14 | How many countries ever change their score, since only they inform P4 |
| P15 | India: its scores over time, described in words. No estimate |

Significance is judged at the 5% level, with standard errors clustered by country for every check except P1 and P2, which follow the paper. A check that cannot be run is reported as not run, with the reason. Looks added after this lock are labelled as added later, whichever way they point.
