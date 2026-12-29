# Theory fit: r11_dincecco_2022

Written by Claude, 29 December 2026, from the plan locked before any regression (07_theory_plan.md, LOCK.txt). No person has checked it.

## Theory
War makes states, and lasting states make later development. In India the British kept many native administrations. If local institutions carry the link, it should be stronger there.

## Result: not supported
634 districts in 28 states and union territories. Standard errors clustered by state.

| Test | Estimate | Standard error | p | Prediction |
|---|---|---|---|---|
| T1 (main): exposure x indirect rule | -0.62 | 0.72 | 0.40 | above zero |
| T2: the same, wild cluster bootstrap | | | 0.40 | |
| T3: link under direct rule | 1.42 | 0.80 | 0.09 | |
| T3: link under indirect rule | 0.80 | 0.83 | 0.34 | larger than under direct rule |

T5: without one state at a time, T1 runs from -1.06 to -0.27 and is never significant.

## Rival view: supported by the fixed rule
Battles were fought near places that were already settled. Exposure is higher where modelled population density in the year 1000 was higher (0.021, standard error 0.010, p = 0.04), inside the same state and at equal geography. The population figures are modelled, so this is weak evidence. With that density held equal in place of today's, the link between battles and light is 2.55 (p = 0.004), so early settlement does not explain it away.

## Reading and limits
The test is weak. It could reliably find only a difference of 2.0 or more, which is larger than the whole link. The British did not choose at random which rulers to keep. Direct or indirect rule is one dummy per district. The paper itself expects old institutions to last under direct rule too (section 2.2), so our result does not contradict it. Its Table 4 splits land tax in 1881 by type of rule: the link is clearer under direct rule, but the estimates are larger, and very uncertain, in the princely states. The result speaks against this one prediction, not against the paper's own evidence on taxes, irrigation and schooling, which we did not replicate.
