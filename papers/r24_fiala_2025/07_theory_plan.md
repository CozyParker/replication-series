# Theory plan: r24_fiala_2025

Locked with the identification file, before any estimate.

Theory: fear closes a road more than length does. A way to travel helps most those girls who were bothered on the way to school before.
Idea from Borker, "Safety First: Perceived Risk of Street Harassment and Educational Choices of Women", World Bank working paper 9731, 2021: women choose a worse college to have a safer way there (abstract only). The step to bicycles and missed school days is ours.

What the authors have on this: girls in bicycle schools are teased less and miss school less often for safety (Table 1). They split their results by the length of the way (Tables 7 and 8), and by nothing else in the parts and the code that we read.

Known before the lock: before the bicycles, about 35 in 100 girls said that they had been teased or whistled at on the way in 2017. Those girls missed more school then: 1.1 days in a week against 0.8. That is needed for the theory, but does not test it.

## Main test
The headline equation, plus T and the product of T with Bicycle school. T = 1 if the girl said before the bicycles that she had been teased, whistled at or called names on the way in 2017 ("not often", "often" or "all the time"), 0 if "never". Answers that the authors filled in are left out. Same weights and errors. The theory says: the product is below zero.

## Verdict rule
- Supported: the product is below zero with p under 0.05.
- Contradicted: the product is above zero with p under 0.05.
- Not supported: anything else. The write-up then gives the interval, to show what the test could have found.

## Second looks (cannot change the verdict)
| Id | Look |
|---|---|
| T1 | The effect for girls teased and never teased before, each with its interval; and never, not often, often or all the time (the last two together) |
| T2 | Fear against length: the products with T and with the length of the way (in hours, and the authors' thirds) in one run |
| T3 | The product with T and the products with age, grade and wealth in one run |
| T4 | Teasing in the school as a whole before the bicycles (share of the other girls) instead of the girl's own answer |
| T5 | Other outcomes: days late; missed school for safety; teased after; left school; days missed in the school records of 2019 |
| T6 | Ratio instead of difference (Poisson) |
| T7 | 9,999 random reorderings of the schools inside their districts; jackknife by school |
| T8 | Missing answers: do teased girls have an answer as often in both groups of schools? |
| T9 | Without days missed before as a control |

## Limits known before the test
Being teased was not drawn by lot. Teased girls differ in other ways, and more teased girls live far away. In the authors' split by length the standard error of such a product is 0.14 to 0.19, so a difference under about 0.3 days a week can be missed. "Teased, whistled at or called names" is a wide question and may miss the fear that keeps a girl at home. Girls who left school because of fear have no answer on missed days.
