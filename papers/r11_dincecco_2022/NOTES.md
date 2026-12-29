# Notes: r11_dincecco_2022 (cycle 6)

- The authors' Stata code was read before the lock (D-010).
- Stata's `ivreg2 ..., r` leaves out the small-sample factor. Our 1.440 becomes 1.389 without it, as published.
- In fit(), all regressors after the first are standardised inside the routine for numerical accuracy. Before this change results differed from a second package from the fifth digit on; now they agree. No reported figure changed at three decimals except the slope without Uttar Pradesh (0.8185 before, 0.8189 after) and the one on sieges (-0.327, now -0.328).
- P5: near pairs of districts have a measured "correlation" above 1 (2.06 in the first bin), because exposure varies far more in the north than elsewhere. The exponential curve therefore fits poorly, and its range (303 km) is rough. We added five other ranges afterwards (A4). The fake maps are Gaussian; real exposure is skewed.
- 34 states and union territories, but some hold one district and carry no information once state effects are in.
- The estimate for the population in the year 1000 rests on modelled figures (HYDE, History Database of the Global Environment).

## Added after the results (03_code/05_added_later.py)
A1 bootstrap without Uttar Pradesh; A2 slope inside Uttar Pradesh; A3 conversion into percent of light; A4 fake maps with other ranges; A5 counts from planned tables. After the first audit: A6 the outcome ln(light); A7 the first-stage F by state and the number of marked districts; A8 the largest usual p-value over the planned checks. The audit's own maps with randomly placed battles are in audit-r11-2026-12-29/audit_maps.py, not in our code.

## Wording in the locked files that is not exact
The plan calls the instrument "distance to the Khyber Pass". It is a yes/no variable for the 50 districts with the lowest travel cost from the pass. The locked file is left as it is.

## An earlier replication
Forshaw and others (2025), Canadian Journal of Economics, was missed in the search and found by the audit. From cycle 7 on, step 3 includes a search for published replications.

## Code from the audit
The figures for randomly placed battles (26% to 39% pass, 1.7% to 3.4% as strong) come from the separate audit: audit/audit_maps.py, output in audit/audit_maps_output.txt. Run: python -I audit_maps.py <Data folder>.

## Deviations from the locked plan
None.

## Grade
Exact, by the rule in PROTOCOL section 4 (1.4646 against 1.465). Given by Claude, not confirmed by a person.
