# Theory plan: r11_dincecco_2022

Drafted by Claude on 29 December 2026 and locked before any regression was run. No person has checked it.

## Theory
War makes states, and lasting states make later development. Rulers under threat built tax offices and local administration, and these outlived the wars. Sources: Tilly C. Coercion, Capital, and European States, 1990. Besley T, Persson T. Pillars of Prosperity, 2011. The paper itself.
In India the British kept many native rulers and their administrations (the princely states, indirect rule) and governed the rest directly. If the inheritance is local institutions, it should be worth more where the old administration was kept.
The paper controls for direct rule but does not test this difference.
A rival view: battles were fought over places that were already worth having. Then exposure follows earlier settlement.

## Data
Indirect rule = 1 minus the authors' dummy for direct British rule (from Iyer, 2010). 634 of the 660 districts have it: 227 indirect, 407 direct. Exposure and controls as in the headline.

## Test
T1 (main): headline model plus indirect rule and exposure x indirect rule, clustered by state. Prediction: product above zero.
T2: T1 with the wild cluster bootstrap by state (null imposed, 9,999 draws) for the product.
T3: the two slopes, one for each kind of rule.
T4 (rival view): exposure on ln(population density in the year 1000), state effects and the ten geographic controls, clustered by state. Rival prediction: above zero. The population figures for the year 1000 are modelled, not counted.
T5: T1 without one state at a time.

## Decision
- Supported: product above zero with p < 0.05 in T1 and in T2.
- Not supported: product at or below zero, or p >= 0.05, in T1.
- Mixed: T1 passes and T2 does not.
- Rival view supported: T4 slope above zero with p < 0.05. This does not decide the first verdict.
T3 and T5 are reported beside this and do not change the verdict. The smallest product that T1 could find with 80% power (2.8 x standard error) is reported.
