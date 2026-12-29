# Notes: r09_becker_2025 (cycle 4)

## Deviations and choices
- The author's Stata file was read before the lock, for variable names and sample rules. D-010 allows opening the package when it is the only data source.
- DHS.dta was not extracted (DHS terms). Infibulation, mobility, cheating and partners are not replicated.
- Bootstrap: p 0.0518 with 9,999 draws, so its own random error is about 0.002. Read it as "at the edge", not as a clear miss.
- P12: India has 14 languages, above the floor of 10, so a p-value is given (0.68).
- 04_after_the_lock.py was added after the results were seen: without South Africa and Kazakhstan, each alone, South Africa without Afrikaans and English. At the audit's request the bootstrap without South Africa and without Afrikaans, and the virginity check by continent, were added on the same day. The write-up reports the main ones as added later and points to after_the_lock.csv for the rest.
- South Africa without Afrikaans and English gives +0.229 on 8 languages (no p-value): the sign does not depend on those two languages. All countries with those two dropped in South Africa: 0.040 (p 0.004; bootstrap p 0.08).
- Ethnographic Atlas entry for Afrikaans: Boers (Cf2), year 1850, herding code 8 of 9. Seen in EA_D_PLACE.dta of the same package.

## Grade
Exact, by the rule in PROTOCOL section 4 (0.0490 against 0.049). Given by Claude, not confirmed by a person.

## Corrections after the first audit (29 December 2026)
- A1 to A5 of AUDIT_r09.md applied; B1 to B5 applied. No locked file and no planned estimate changed.
- countries_equal.csv was added at the audit's request: two figures in the equal-country line of the write-up.
- Until the audit, this file wrongly said that all later looks were labelled in the write-up.
- Table 2 column 2: our standard error 0.1157 has the small-sample factor; Stata's ivregress leaves it out by default. Without it 0.1152 (audit).
- The lock time was written by the session that ran the estimates. The records fit it but do not prove it. From the next paper on, the checksums are posted in the thread before estimation.
