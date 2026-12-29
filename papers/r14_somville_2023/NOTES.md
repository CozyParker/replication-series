# Notes: r14_somville_2023 (cycle 8)

- Second choice of cycle 8. The first, r13_jorda_2024, was set aside because it fails two gates (its NOTES.md).
- The authors' Stata code and codebook were read before the lock (D-010). The article was read through a web tool that summarises pages. The appendix was not read; the working paper (HEID WP 09-2019) was looked up the same way after the results, for the payment only: it does not say whether the payment is in the wage.
- Table 9 Panel A is compared with the authors' corrigendum in the package, not with the printed page.
- The error formula follows Stata's xtreg, fe with errors by household: household effects are not counted as parameters.
- P4: the lot is dealt again inside village and sex, 34 groups of six (some with fewer after three households dropped out).
- P12: closest to zero without the one household that holds half of the 22 weeks with no food spending.
- P16 uses only pairs of interviews one week apart. All weeks without a wage fall out.

## The interview payment (found after the results)
The locked plan names the risk (Threats, third point) but no check. 03_code/05_payment.py and 04_added_later.py hold what was added:
- payment_facts.csv: 2,068 weeks follow an interview in the week before; lowest wage 150, exactly 150 in 1,170. The respondent's own wage is never below 150 there and exactly 150 in 1,599. The 617 other weeks hold all 321 weeks without a wage, 8 between 1 and 149, and 6 at exactly 150.
- wage_less_payment.csv, wage_less_payment_draws.csv: the headline and ten more outcomes with 150 taken off the wage, or off total income, in weeks after an interview. A5 in added_later.csv takes 150 off by another rule (every wage of 150 or more); same reading (-0.0106).
- payment_and_earnings.csv: payment and earned wage side by side.
That the payment is counted as wage is our inference. The article says that the average household has wage revenue in 87 percent of the weeks; the recorded wage gives 86.8% and the wage without the payment 45.0% (mean over households; found by the audit).

## Other looks added later (04_added_later.py)
A1 without weeks with no food spending; A2 without first interviews; A3 and A4 weeks after and not after an interview; A5 see above; A6 wage above 150; A7 weeks with a wage and with food; A8 0 or 150 rupees only; A9 logarithm of amount plus one; A10 other outcomes in weeks with a wage; A11 money into the account; A12 week without a wage against other weeks. food_by_wage.csv and no_wage_weeks_account.csv are plain counts. sizes.csv turns the slopes into percent.

## Added after the first audit (03_code/07_added_after_audit.py, added_after_audit.csv)
B1 the 87% figure; B2 offered households that ever used the account (73 of 102, all bank records); B3 the weeks without a payment (look A4 above) with new draws, zero-food weeks out, units of 100 rupees and one household out; B4 weeks with and without a payment in one model; B5 the theory test with the payment taken out; B6 means compared with the paper; B7 how far the weeks without food spending sit in one household. Household numbers are left out of the public tables (PROTOCOL section 6).

## Deviations from the locked plan
None.

## Grade
Exact, by the rule in PROTOCOL section 4, judged at the two printed decimals as the plan says (-0.052 against -0.05). Given by Claude, not confirmed by a person.
