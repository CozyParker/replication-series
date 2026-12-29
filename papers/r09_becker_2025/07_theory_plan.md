# Theory plan: r09_becker_2025

Drafted by Claude on 29 December 2026 and locked before any estimate was run. No person has checked it.

## Theory
Giuliano P, Nunn N. Understanding Cultural Persistence and Change. Review of Economic Studies 88(4):1541-1581, 2021. Customs persist where life still resembles the ancestors' life, and weaken where it has changed. The original measures change with climate instability across generations. Applying the idea to city life is our extension, not theirs.

The replicated paper uses city residence only as a control and reports no split by it.

## Prediction
City life is far from herding life. So ancestral herding should matter less for people in cities.

## Test
T1 (main): y = herding + city + herding x city + country effects, clustered by language, people with known residence. Prediction: interaction below zero.
T2: the same with country x city effects.
T3 (second prediction): herding x age, with year-of-interview effects. If the custom fades over time, older people carry more of it: interaction above zero.
T4: T1 without one country at a time.

## Decision
- Supported: T1 interaction below zero with p < 0.05, and T2 also below zero with p < 0.05.
- Not supported: T1 interaction at or above zero, or p >= 0.05 in T1.
- Mixed: T1 passes and T2 does not.
T3 and T4 are reported beside this and do not change the verdict. The smallest effect that T1 could find with 80% power (2.8 x standard error) is reported, so that a null can be read correctly.
