# Theory test: r20_singh_2024

Drafted by Claude, 30 December 2026. The plan (07_theory_plan.md) was locked before any estimate.

**Theory:** bending the numbers is a habit that neighbouring schools share (from Glaeser, Sacerdote and Scheinkman 1996; the step to schools is ours).
**Verdict by the locked rule: Contradicted.** T1 is above zero with p below 0.05, but the interval of T2 is below zero.

Likeness: 0 = as by chance, 1 = always the same. Group = the author's cluster of neighbouring schools.

| Id | Test | Result |
|---|---|---|
| T1 | Flag, paper schools (main) | 0.029, p = 0.046 (0.07 if one side is doubled; the plan does not say which); 726 schools, 98 groups. Smallest it could find: 0.044 |
| T2 | Likeness of the answers, paper minus tablet (main) | -0.211 (-0.352 to -0.065) |
| T3 | T1, shuffles within block and kind of school | 0.029, chance gives 0.024, p = 0.60 |
| T4 | T1 by subject | mathematics 0.007 (p = 0.56), Telugu 0.015 (p = 0.26), English 0.016 (p = 0.24) |
| T4 | Likeness of the answers | paper 0.051 (p = 0.007), tablet 0.262 (p = 0.0001) |
| T5 | Average score | paper 0.046 (p = 0.006), tablet 0.263 (p = 0.0001), difference -0.217 (-0.353 to -0.080) |
| T5 | Flag | tablet 0.126 (p = 0.0001), paper minus tablet -0.097 (-0.174 to -0.014) |
| T6 | T1 without the schools moved by the village rule | 0.036, p = 0.017; 655 schools |
| T7 | T1 for pairs | two government schools 0.055 (p = 0.020), two private 0.026 (p = 0.13), one of each -0.019 (no test run) |
| T8 | Flags of the three subjects within a school | 0.56 |
| T9 | Groups with every paper school flagged; with none | 5 (chance 5.8, range 2 to 10); 3 (chance 2.3, range 0 to 5) |

**Added later (06_added2.py):**
- Tablet, likeness of the answers, shuffles within block: 0.262, chance gives 0.265, p = 0.83.
- With the class score held equal: paper 0.034 (p = 0.021), tablet 0.022 (p = 0.034).

**Added after the audit (08_after_audit.py):** likeness within groups of the retest score itself, tablet schools: 0.28 (p = 0.05), 0.19 (p = 0.13), 0.05 (p = 0.35); of the official score: 0.38, 0.36, 0.23.

**Reading.** A school is alike with itself over the three subjects (0.56), far more than with its neighbours (0.03). That fits a choice made in each school. The small likeness of flags among paper schools is not seen within blocks, and not in any one subject. T7 points to government schools, as a shared supervisor would predict, but it is one of many looks and was not part of the rule. The flag marks high and similar answers, not proven help: 7% of tablet schools have it too (57% of paper schools, in at least one subject). Our second main test assumed that tablet schools show how alike schools are without help. If help hides real differences between areas, likeness falls in paper schools for that reason too. And the likeness of tablet schools may come in part from an error that the tablet tests of one group share: official minus retest score is alike within tablet groups (0.34, 0.54 and 0.30), but not within paper groups (0.00, -0.03 and -0.07). So the test speaks against a strong habit shared by neighbours, but cannot rule out a weak one.
