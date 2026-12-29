# Theory plan: r10_garriga_2025

Drafted by Claude on 29 December 2026 and locked before any regression was run. No person has checked it.

## Theory
A law that frees the central bank works only where leaders cannot ignore the law. Sources: Bodea C, Hicks R. Price Stability and Central Bank Independence: Discipline, Credibility, and Democratic Institutions. International Organization 69(1):35-61, 2015. Garriga AC, Rodriguez CM. More effective than we thought: Central bank independence and inflation in developing countries. Economic Modelling 85:87-105, 2020.
A rival view: Acemoglu D, Johnson S, Querubin P, Robinson JA. When Does Policy Reform Work? The Case of Central Bank Independence. Brookings Papers on Economic Activity, Spring 2008. They expect reform to matter most where limits on leaders are middling: it is undone where limits are weak, and little needed where they are strong.
The replicated paper does not test either.

## Data
Democracy is the revised combined Polity score in the author's file. It is stored as the original score plus 11, so 1 to 21. Four rows with 0 are treated as missing. Last year's value is used, divided by 20 so that 0 is the least and 1 the most democratic. Outcome: D, defined in 01_identification.md, in points. Sample: headline rows with last year's Polity score.

## Test
T1 (main): D on CBI last year, democracy last year, their product, D last year, country effects and year effects, clustered by country. Prediction: product below zero.
T2: T1 without D last year.
T3 (rival view): three groups by last year's original Polity score (-10 to -6, -5 to 5, 6 to 10), a separate CBI slope for each, same controls. Rival prediction: the middle slope is below both others.
T4: T1 without one country at a time.

## Decision
- Supported: product below zero with p < 0.05 in T1 and in T2.
- Not supported: product at or above zero, or p >= 0.05, in T1.
- Mixed: T1 passes and T2 does not.
- Rival view supported: the middle slope is below each of the other two with p < 0.05 for both differences.
T4 is reported beside this and does not change the verdict. The smallest product that T1 could find with 80% power (2.8 x standard error) is reported.
