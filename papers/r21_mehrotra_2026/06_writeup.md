# Write-up: r21_mehrotra_2026

Drafted by Claude, 30 December 2026.

## Do villagers trust a woman with less money? A replication from Chhattisgarh

**Paper:** Mehrotra, R., "Stereotypes or prejudice: Behavioral evidence of gender discrimination from rural India", Journal of Behavioral and Experimental Economics 122, 102556, 2026. Open access. We read it through a web tool, almost to the end.

### The idea
In an experiment, people can send money to a stranger. The sum is tripled, and the stranger decides how much to send back. So sending money is a sign of trust. Do people send less when they learn that the stranger is a woman?

### Method
March 2016, Chhattisgarh. 472 people from 11 villages were senders, and 44 people from another village (22 women, 22 men) were receivers. Each sender got 50 rupees and could send 0 to 50, in steps of 5.

- **Round 1:** the sender draws a number. Nobody says who the receiver is.
- **In between:** a lottery about risk, and four statements about the role of men or of women.
- **Round 2:** the sender draws a first name and hears if it is a woman or a man.
- **Round 3:** some senders are offered one person by name and hear how much this person had sent back before; they may keep this person or play with an unknown one. Others are offered a woman and a man and may take one or nobody. Only a few chosen receivers were used here.

In each round there is also a second game, in which nothing can come back. It measures giving. The draw was blind, so chance decides if the receiver is a woman.

Our main number compares the amounts of round 2, with the village and the interviewer held equal. We built everything again in Python.

### Result against the paper
| Rupees sent to a woman, minus to a man | Article | Ours | People |
|---|---|---|---|
| **Trust game, round 2 (headline)** | **-1.90 (0.83)** | **-1.90 (0.83)** | **472** |
| Giving game, round 2 | -0.60 (0.63) | -0.60 (0.63) | 472 |
| Trust game, round 1, sex not told | 0.51 (0.84) | 0.51 (0.84) | 472 |

Standard errors in brackets. The grade is Exact. That word describes the match, not how strong the result is.

We compared 418 numbers of Tables 1, 3, 4, 5, 6 and 7. 391 are the same at the printed digits. Another 23 differ by one in the last digit, mostly because the article seems to cut or raise the last digit and we round it. Four differ more. None of them is the headline or changes a clear result:

- Table 1: a standard deviation of 3.19 (giving in round 2, all senders to a woman). We get 6.28.
- Table 3, panel C, column 5: -0.02. We get +0.02.
- Table 3, panel C, column 6: 0.24. We get -0.24. A standard error of 0.70 there is 0.67 for us.

We read these four twice, but only through a web tool. We did not compare Table 2, the appendix tables 8 and 9, and the figures.

The author also gives p-values from random draws. We made our own for Table 3, panels A and B, with 9,999 draws each (after the audit asked for it; planned in P1). For the headline we get 0.02 in both ways, like the article. Over all 24 values the largest difference is 0.03 (04_outputs/random_p.csv).

**What it means.** Men get 9.9 rupees on average and women about 1.9 less: 19% less, with a 95% interval from 3% to 36%. The article says 22%, because it divides by the average over all receivers. That is 0.18 standard deviations, a small effect. The interval in rupees runs from -3.5 to -0.3. The smallest effect that this design finds with 80% power is 2.3 rupees, with senders or with receivers as units. That is more than the effect found.

We searched for an earlier replication by another team and found none.

### How sure can we be?
**What holds**

- **Only 44 names.** "Woman" or "man" is a trait of the 44 receivers. We drew 9,999 new lots of who is a woman among them: p = 0.025. Standard errors by receiver give p = 0.026. The author did not cluster, because the lot is drawn for each sender.
- **No single name drives it.** Leaving out one receiver at a time gives -2.2 to -1.5. In 43 of 44 cases p is below 0.05; in one it is 0.06. Names of the same sex do not differ more than by chance (p = 0.54).
- **Three outcomes.** With the Holm correction, trust has p = 0.044, the share returned 0.006 and giving 0.34. (The share returned is weaker if errors go by receiver, see below.)
- **Cut at 40 rupees:** -1.85 (p = 0.025).

**What weakens it: these senders had already sent less before.** In round 1 nobody knew who the receiver was. But the people who later drew a woman had already sent 1.5 rupees less in the trust game (p = 0.08; 0.09 with new lots over the names, added later) and 1.2 rupees less in the giving game (p = 0.04; 0.06, added later). The name cannot have caused that, because it came later. The draw was blind, so chance is the likely reason. It is a feature of this one draw and not a fault of the author.

- With the round 1 amount held equal, the effect is **-1.08 (interval -2.5 to +0.3, p = 0.13)**. With both amounts of round 1 and 17 traits held equal it is -0.84 (p = 0.25). The change from round 1 to round 2 differs by -0.43 (p = 0.59).
- The simple comparison is still a fair test, because the draw was blind. But one draw can be unlucky, and here we can see it. So a good part of the 1.90 may be a difference between the people and not an effect of the name. The effect may still be there: the interval holds -1.90 and zero.
- Over all 19 traits and amounts together, the two groups differ no more than by chance (p = 0.56, new lots over the names; 0.57 over the senders; added later). The planned form of this joint test gives p below 0.001, but one trait with very few people causes that. None of the 17 traits differs clearly alone (lowest p = 0.11).
- The article says so too: the traits of senders are balanced. It does not discuss the round 1 amounts, and does not hold them equal.

**The author's second look** puts both rounds together: does a woman get less in round 2 than in round 1? The answer is -2.52 (p = 0.03). By receiver, p is 0.059, and 0.061 with new lots over the names. This compares other women and men in round 1, so it does not take out the difference between the people. If each sender is compared with himself or herself, it is -1.65 (interval -3.7 to +0.4, p = 0.12; added later).
In this table rounds are coded 1 and 2, so the row "matched with a female receiver" (3.06) is for a round 0 that does not exist. With rounds coded 0 and 1 it is 0.54 (p = 0.52).

**Other ways to count.** The share of people who send anything does not fall (+2.9 points, p = 0.48). Fewer send 20 rupees or more (-7.3 points, p = 0.04). Among those who send something it is -3.1 rupees (p = 0.001; -1.9 and p = 0.02 with round 1 held equal, added later). But those who send are chosen by their own decision. In logs there is no clear effect (-0.05, p = 0.62).

**Women and men as senders.** Women send 2.5 rupees less to women (p = 0.04), men 1.4 less (p = 0.26). The difference is not clear (p = 0.56). With the round 1 amount held equal it is -0.8 for women (p = 0.38) and -1.3 for men (p = 0.23) (added later).

**A few rows do not add up.** In 5 of 472 rows of round 2 the sent and the kept money do not sum to 50. Without them the result is -2.03 (p = 0.02). With 50 minus the kept money in these rows it is -1.83 (p = 0.03). Both added later.

### Do people expect less from a woman?
The article concludes that people act on a belief, that women send less back, and not on dislike. It gives two arguments. In round 2 trust falls and giving does not. And in round 3 people did not avoid women:

- One name offered: 83% kept a woman, and 71% kept a man. With the past of the receiver held equal, the difference is +14 points (standard error 5). We match that.
- Two names offered: 56% took the woman, 31% the man, 13% nobody. The woman was taken by 70% when she had sent back more than the man, and by 41% when she had sent back less (shares by past added later).

This speaks against dislike, though only a few chosen receivers were used.

The data hold a more direct question on the belief: how much of the money the sender expects back. The article does not report it. It was asked only of those who sent something.

- **People do not clearly expect less from women:** 53% of the tripled money from a woman, 56% from a man. The difference is -1.8 points (interval -6.7 to +3.0, p = 0.46).
- With the expected share held equal, the amount sent to women among these people is still 3.0 rupees lower (p = 0.002; without it 3.1).
- So this question does not support the belief. But it was asked after the choice, so it is only a hint. It does not show dislike either, and round 3 speaks against that.
- Is the fall in trust larger than the fall in giving? The difference is -1.3 rupees (p = 0.075; added later). The author holds giving equal instead, and gets -1.49 (p = 0.04). We match that. With the round 1 amount held equal too it is -1.02 (p = 0.11; added later).

**Do women send less back?** Yes in round 1: 33% against 45% on average over all possible amounts (-11.8 points, p = 0.02, 44 people). In round 2 it is -8.5 points (p = 0.16). In the author's tables the shares differ by 10 and 8 points and are very clear, because they count senders. By receiver, p is 0.09 and 0.21 (added later). Everyone expects too much: senders expect more than half, and get back 36% from women and 43% from men. The gap between hope and result is 5.8 points larger for women, which is not clear (p = 0.12; by receiver 0.42) (added later).

### Does a label move the undecided?
Our idea, written down before the results: someone who is sure about the other person has made up his or her mind. A name changes only the choice of those on the edge. The source of the idea is Phelps (1972), whose text we did not read; the step to the undecided is ours. We say "on the edge" for the 98 people who expected to get back about what they sent.
**By our rule: Not supported.** The numbers point the other way. People on the edge react less, not more (+2.6 rupees, p = 0.23), and so do those who sent a middle amount in round 1 (+3.5, p = 0.10). Women lose 2.8 rupees among the others who sent something (p = 0.02), and nothing clear on the edge (+0.6, p = 0.74). But the test is weak: it could only find a difference of 6 rupees. Details in 07_theory.md.

### Limits

- 472 people in one region, small sums, 5 to 16 March 2016.
- The four statements about roles came just before round 2. The effect is of names and statements together. The article says that the order was kept fixed, and that the lottery and the statements stand there so that round 1 does not carry over. It does not test the order.
- A first name may tell more than the sex, for example the religion. The receivers' last names were not told, so that caste stays hidden.
- We show a weak point of the main number. We do not show that there is no discrimination.

### More looks added later

- Headline with both round 1 amounts held equal: -0.88 (p = 0.20). With the round 1 trust amount held equal and errors by receiver: p = 0.13.
- The sexes drawn in rounds 1 and 2 are not linked (p = 0.40). With the sex of round 1 held equal the headline is -1.89 (p = 0.02).
- The groups of the theory test by the amount of round 1: see 07_theory.md.

### Files and sources
Code in 03_code, plan in 01_identification.md and 07_theory_plan.md (locked before any estimate), all matches in 05_comparison.csv. Data: the author's package, https://zenodo.org/records/17109143, CC BY 4.0 (Creative Commons Attribution). Answers of single people are not in our files.

Claude, an AI (artificial intelligence) model, wrote the code and drafted this text. No person has checked the numbers.
