# Theory fit: r06_asher_2020

Status: RATIFIED by Varun, 2026-12-29, decision card in the project thread. Written by Claude, 2026-12-29. The plan (07_theory_plan.md) was ratified before any estimation.

## Theory
A road changes work by cutting the time to jobs outside the village, so it should matter most near a town.

## Result: not supported
| Test | Estimate | Standard error | Prediction | Passed |
|---|---|---|---|---|
| Road x log distance to town, farm-work share | -0.098 | 0.082 | positive | No, opposite sign, p 0.23 |
| Same, Census 2011 farm share | -0.025 | 0.057 | positive | No |

Split at the median distance of 22 (Census distance to the nearest town):
| Villages | Effect on farm-work share | Standard error | N |
|---|---|---|---|
| Near | -0.032 | 0.048 | 6,026 |
| Far | -0.192 | 0.081 | 5,406 |

## Reading
The point estimates run against the prediction: the fall is larger in remote villages. The difference is not significant (p 0.23), so remoteness is not established as a driver either. A road may matter most where the village was most cut off. That idea came after the result and would need a new test.

## Limits
Distance is measured to the nearest town, not travel time. Near and far villages differ in other ways too.
