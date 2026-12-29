# Theory test plan: r06_asher_2020

Status: RATIFIED by Varun, 2026-12-29, decision card in the project thread. Fixed before any estimation.

Theory (theory 1 of cycle 2): a road changes work by cutting the time to jobs outside the village, so it matters most where a town is within commuting reach.

Prediction: the fall in the farm-work share is larger in villages nearer a town.
Test: add Road x log(1 + distance to town), centred, to the headline equation. Instruments: above cut-off, and above cut-off x the same distance term. The distance term also interacts with both slopes.
- Supported: interaction positive with p below 0.05. The headline effect is negative, so positive means weaker far away.
- Not supported: anything else. If the 95% interval is too wide to exclude a meaningful difference, we say the test is inconclusive.
Backup, reported whatever it shows: near and far halves, split at the median distance.
Second outcome: the same test on the 2011 Census farm share.

Theory 2 (women take over farm work when men leave) is reported as description only. We had seen the paper's Table A5 (men 21-40: -0.085; women 21-40: -0.020) before writing it, so it cannot count as a test.
