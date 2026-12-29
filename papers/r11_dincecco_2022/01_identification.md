# Identification: r11_dincecco_2022

Drafted by Claude on 29 December 2026 and locked before any regression was run. No person has checked it (D-051). Seen before the lock: the paper and its published tables, appendix tables A.9, A.10, A.11, A.12, A.21 and A.25, parts of the authors' code, and the data file's variable names, counts and summary statistics, also of exposure by type of colonial rule. The sample rule was counted: it gives 660 districts in 34 states and union territories, as published.

## Question
Are Indian districts that lay near more pre-colonial battles more developed today?

## Estimand
The average difference in logged night light, 1992 to 2010, between districts of the same state with different exposure to battles, at equal population density and geography. Exposure is the sum of 1 / (1 + distance in kilometres) over land battles between 1000 and 1757 within 250 kilometres. The authors read it as an effect of war. We treat it as an association.

## Equation (from the authors' code)
ln(0.01 + light) = a + b * exposure + c * ln(population density 1990) + state effects + ten geographic controls + e. OLS (Ordinary Least Squares), robust standard errors (HC1, the Stata default). Controls: latitude, longitude, altitude, ruggedness, precipitation, land quality, suitability for dry rice, wet rice and wheat, malaria risk. Four island districts are left out.

## Assumptions for a causal reading
1. Inside a state, at equal geography and population density, battles did not happen where development would have been higher anyway.
2. The battle record is equally complete in rich and poor places.
3. Population density today is not itself a result of the battles.

## Threats
- Neighbouring districts share battles and share light, so 660 districts are far fewer than 660 separate pieces of evidence. Exposure is smooth in space by construction.
- Battles are recorded where chroniclers were: near capitals and rich plains.
- The number 0.01 added before the logarithm spreads out the darkest districts.
- Exposure is skewed: 155 of 660 districts have zero, the largest value is 0.60, and the top districts lie in Punjab, Haryana and Delhi.
- Night light is not income.

## Target and grade
Headline: Table 1 column 3, 1.465 (0.370), N 660. Grades as in PROTOCOL section 4.

## Planned checks (each must appear in the write-up)
Model = headline model unless stated. For P4 and P6 to P15 both robust and state-clustered standard errors are reported. Significance is judged at 5% with standard errors clustered by state (t with 33 degrees of freedom, or states minus 1).

| Id | Check |
|---|---|
| P1 | Table 1 columns 1 and 2 |
| P2 | Table 2 column 3: distance to the Khyber Pass as instrument, two-stage least squares, with the first-stage F |
| P3 | Headline clustered by state, and the wild cluster bootstrap by state (null imposed, Rademacher weights, 9,999 draws). The bootstrap is the main stress test. The authors report 0.129 |
| P4 | Without one state at a time: range of b, and states whose removal changes significance |
| P5 | Fake maps: 2,000 smooth random maps with the same spatial range as exposure, put in place of exposure. Share with a robust t at least as large as the real one |
| P6 | Other forms of the outcome: ln(1 + light), inverse hyperbolic sine, light itself |
| P7 | Without population density in 1990; and with population density in the year 1000 in its place |
| P8 | Adding exposure to battles of 1758 to 1839 and of 1840 to 1946 |
| P9 | Only districts with exposure above zero |
| P10 | Without the ten brightest districts |
| P11 | Without districts with average light below 0.1, where the added 0.01 matters most |
| P12 | Effects for grid squares in place of states, clustered by grid square |
| P13 | Exposure within 100 and within 500 kilometres |
| P14 | Without Punjab, Haryana, Himachal Pradesh, Chandigarh and Delhi |
| P15 | Adding exposure to sieges |

P5 detail: residual range is not used. For exposure, after removing its mean, the correlation between pairs of districts is computed in 50-kilometre bins; an exponential curve exp(-distance/r) is fitted by least squares up to 1,000 kilometres; maps are Gaussian with that curve; seed 11.
A check that cannot be run is reported as not run, with the reason. Looks added after this lock are labelled as added later, whichever way they point.
