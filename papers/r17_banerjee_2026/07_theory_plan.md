# Theory plan: r17_banerjee_2026

Drafted by Claude on 30 December 2026 and locked before any estimate was run. No person has checked it.

## Theory
Harm is concentrated in few places, so police effort pays most there. The same checkpoints should prevent more night accidents where many accidents happened before.
Source: Weisburd D. The Law of Crime Concentration and the Criminology of Place. Criminology 53(2):133-157, 2015. Citation confirmed; the text was not read. It is about crime, not about road accidents.
What the authors of our paper did: they used accidents in 2008 to 2010 to form the strata of the lot, and as a control in other tables. In the parts of the paper and the list of appendix tables that we could read, they do not test if the effect differs with them.
Rival view, close to the authors' own model: drivers learn where checkpoints are and drive around them. Busy areas have more roads to choose from. Then the effect is no larger, or smaller, where accidents are many.
What would count against the theory: the same or a smaller effect in stations with many past accidents.

## Test
Z = the log of accidents in 2008 to 2010 in the station, minus its mean, divided by its standard deviation across the 183 stations.
T1 (main): the headline equation, plus fixed x period x Z and rotating x period x Z, and Z x month effects (so that seasons may be stronger in busy stations). Outcome: night accidents a day. Errors clustered by station. Prediction: rotating x period x Z below zero.
T2: T1 for all checkpoints together (treated x period x Z; one treated group, with police-lines x period kept).
T3: the same as T1 with three groups of stations by past accidents (thirds).
T4: T1 with accidents in percent: Poisson regression with station effects and Z x month effects. Does the percent change grow with Z, or is it the same in all stations?
T5: T1 with highway stations in place of Z; and both together.
T6: T1 for day accidents (should not move) and for night deaths.
T7: T1 without one station at a time.
T8: 2,000 new draws of the lot, as in P3, for the T1 and T2 coefficients.

## Decision
- Supported: the coefficient on rotating x period x Z in T1 is below zero with p < 0.05, and so is the one in T2.
- Mixed: below zero with p < 0.05 in only one of the two.
- Contradicted: above zero with p < 0.05 in T1. The rival view is then reported as closer to the data.
- Not supported: everything else.
The smallest coefficient that T1 could find with 80% power (2.8 x standard error) is reported beside it. T3 to T8 do not change the verdict.
Stations with few accidents have few to lose. A larger effect in busy stations may then only mean the same percent change. T4 tells the two apart and is reported beside the verdict.
