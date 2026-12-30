# Identification: r21_mehrotra_2026

Drafted by Claude on 30 December 2026 and locked before any estimate was run. No person has checked it (D-051). Seen before the lock: the article with its tables; the author's code; the field protocols; column names. From the answers we saw only things that cannot show the result: how many people sent each amount in the first two games of round 1, how many expected which share back in round 1, that all amounts are multiples of 5, group sizes, and how many people drew each receiver.

## Question
Do people trust a woman with less money than a man, once they know who the other player is?

## Design
472 villagers (senders) in Chhattisgarh, March 2016. Each gets 50 rupees and may send a part to a receiver in another village. The amount is tripled, and the receiver sends back what he or she wants (trust game). In a second game nothing can come back (dictator game: giving only). In round 1 the sender draws a number and does not know who the receiver is. Then come a lottery on risk and four statements on the role of men or women. In round 2 the sender draws a name and hears the name and the sex of the receiver. There are 44 receivers: 22 women and 22 men. The article speaks of 12 villages: 11 of senders and one of receivers.

## Estimand and equation (from the author's code)
Sent_i = a + b x woman_i + village + interviewer + error, round 2. No weights, robust standard errors. Headline: b in the trust game without other traits.
Pooled: both rounds, with woman, round, and woman x round. Rounds are coded 1 and 2, so the row "matched with a female receiver" there is for a round 0 that does not exist. Only the product of the two can be read.

## Assumptions
1. The draw was blind, so the sex of the receiver is by chance.
2. The name tells sex only. It may also tell caste, age or religion.
3. People see round 2 as a new game and not as an answer to round 1. Nobody learnt the result of round 1 before.

## Threats
- 472 senders, but only 44 names. Everyone who draws the same name gets the same treatment. The effect of "woman" rests on 22 women against 22 men. The author's standard errors count senders.
- The four statements on roles come just before round 2. They may make people think of sex. The effect is of names and statements together.
- Round 1 comes always first, so a change between rounds may be time.
- Many people send nothing (floor at 0).
- Several outcomes were tested.

## Target and grade
Headline: -1.90, standard error 0.83, 472 people. Grades as in PROTOCOL section 4.

## Method
Everything is written again in Python from the files of answers. We do not have Stata.

## Planned checks (each must appear in the write-up)
Significance is judged at 5%, two-sided. "Headline" means Table 3, panel B, column 1. "Pooled" means the product in panel C, column 1.

| Id | Check |
|---|---|
| P1 | Every coefficient, standard error, number of people, R squared and mean of Tables 1, 3, 4, 5, 6 and 7. P-values from the author's random draws are compared with our own draws and not counted as matches |
| P2 | Names, not people: 9,999 new lots of who is a woman among the 44 receivers, and standard errors by receiver, for the headline and pooled |
| P3 | Is it one name? Leave out each receiver once; and the spread between names of the same sex |
| P4 | Balance: round 1 amounts and the traits by the sex of the receiver in round 2, with a joint test |
| P5 | Round 1 amount held equal in round 2 |
| P6 | Holm correction over the three outcomes a sender decides or meets in panel B (trust, share returned, giving) |
| P7 | Men and women as senders apart, with a test of the difference |
| P8 | Yes or no: did they send anything; and did they send 20 rupees or more |
| P9 | Expected share back: do senders expect less from women in round 2? Is the amount sent lower with the expectation held equal? (After the choice, so only a hint) |
| P10 | Did women send back less? By receiver, 44 people, both rounds, with every amount weighted the same |
| P11 | Panel C with rounds coded 0 and 1: the effect of an unknown woman in round 1 |
| P12 | Size: in percent of the amount sent to men, in standard deviations, with 95% intervals; the smallest effect the design could find with senders and with receivers as units |
| P13 | Skewed amounts: the outcome in logs (1 + amount), and cut at 40 rupees |

A check that cannot be run is reported as not run, with the reason. Looks added after this lock are labelled as added later, whichever way they point.
