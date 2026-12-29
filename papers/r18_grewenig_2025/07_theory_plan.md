# Theory plan: r18_grewenig_2025

Drafted by Claude on 30 December 2026 and locked before any estimate was run. No person has checked it.

## Theory
Breaking a norm is a risk. People follow a custom because others may turn against those who break it. So when a norm is put before their eyes, people who dislike risk should move towards it more.
Source: Akerlof GA. A Theory of Social Custom, of Which Unemployment May be One Consequence. Quarterly Journal of Economics 94(4):749-775, 1980. Citation confirmed; the text was not read. In that theory the cost of breaking a custom is a loss of reputation. The step to dislike of risk is ours.
What the authors of our paper did: they use risk tolerance as a control. Their code tests if the effect differs by region, city, age, school, mother's work, parents' degree and way of recruitment (Table O4), by prior beliefs (Table 4) and by how much people want to meet others' expectations (Table O7). It builds a variable for the treatment times risk tolerance, but no table uses it.
Rival view: the treatments only tell people something, or bring it to mind. Then risk should not matter.
What would count against the theory: people who like risk move as much as others, or more.

## Test
R = the answer on taking risks (0 to 10), minus its mean, divided by its standard deviation, among the 2,000. Missing: set to zero, with the dummy.
The norm in the treatments says that mothers should work less (91 of 100) and says it less for fathers (41 of 100). So for girls, towards the norm means fewer hours.
T1 (main): the headline equation for girls plus treated x R. Prediction: above zero, because girls who like risk cut their hours less.
T2: the same for girls and boys together, with female x treated.
T3: girls in two halves by risk (the authors' cut, the median).
T4: T1 for the gap in the family. Prediction: below zero.
T5: T1 with patience in place of risk; and both together.
T6: T1 for hours without a child. Should be zero.
T7: does the treatment change the answer on risk itself? It was asked after the treatment. If so, T1 is hard to read.
T8: 2,000 new draws of the lot for T1 and T2.
T9: T1 for each of the three treatments.
T10: T1 with treated x the wish to meet others' expectations beside it.

## Decision
- Supported: the coefficient on treated x R is above zero with p < 0.05 in T1 and in T2.
- Mixed: above zero with p < 0.05 in only one of the two.
- Contradicted: below zero with p < 0.05 in T1.
- Not supported: everything else.
The smallest coefficient that T1 could find with 80% power (2.8 x standard error) is reported beside it. T3 to T10 do not change the verdict.
