# Theory plan: r14_somville_2023

Drafted by Claude on 29 December 2026 and locked before any estimate was run. No person has checked it.

## Theory
A buffer has to be filled before it can help. A new account is empty. In the first weeks it cannot pay for food in a bad week. It can only take in money in a good one. So the tie between wage and food should loosen step by step, as savings build up.
Source: Deaton A. Saving and Liquidity Constraints. Econometrica 59(5), 1991: households that cannot borrow hold a small stock of savings and use it to even out spending.
The authors do not test whether the effect grows over time (read through a web tool).
What would count against it: an effect that is as large in the first weeks as in the last. That would point to another road, such as attention, planning, or trust in the bank.

## Data
Weeks since the start of the interviews in the village: 1 to 13 (February to May) and 21 to 24 (July and August). Outcome: food, as in the headline.

## Test
T1 (main): the headline equation plus asinh(wage) x week and asinh(wage) x week x offered, and week x offered, with week in tens of weeks. Prediction: the triple product is below zero.
T2: randomisation test for the triple product: the offer dealt out again inside village and sex groups, 10,000 draws, seed 14.
T3: d2 in weeks 1 to 6, 7 to 13 and 21 to 24, on their own.
T4: the balance in the account by week, offered households. Descriptive: does the buffer fill?
T5: T1 for total spending and for calories of all food.
T6: good weeks and bad weeks apart: wage above and below the household's own mean, each times offered. The theory says that an empty account can first catch good weeks. Descriptive.
T7: T1 without one village at a time.

## Decision
- Supported: triple product below zero with p < 0.05 in T1 and in T2.
- Mixed: below zero with p < 0.05 in only one of the two.
- Not supported: at or above zero, or p >= 0.05 in both.
The smallest product that T1 could find with 80% power (2.8 x standard error) is reported beside the headline. T3 to T7 do not change the verdict.
