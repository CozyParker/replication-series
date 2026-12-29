# Notes: r18_grewenig_2025

- **Data build.** The authors' sample is everyone with a survey weight: 2,000 of 2,063 people. The authors corrected answers of four people after their comments; we do the same. The code reads these corrections from the authors' do-file, so that no answer of a person stands in our files.
- **School answers written by hand** are coded by the authors and then moved by one step like the coded answers. Our first version did not move them, and girls were off in the third digit (-2.606). We follow the authors, to match.
- **Guesses about the norm:** 0 and one guess above 100 are set to missing, as in the authors' code. Without that Table 4 did not match.
- **Missing characteristics** are set to the mean, with a dummy. In the authors' code the means also use people from a survey in 2018. This changes no coefficient of interest, because the dummy takes it up.
- **Living without parents** counts as missing for "both parents".
- **Joint balance test (P5).** The planned form gave p = 0.0000 for girls. The cause is dummies for missing answers that are true for very few people. Without them p = 0.50 (A1, added later). Both are reported.
- **Order in the second survey.** The working paper says that hours were asked again first, before the second experiment (Section 3.2.2). We use that first answer.
- **P10:** the planned check speaks of the question without a child; both own hours and the gap were run.
- **Added later:** A1 joint balance test; A2 change between the surveys, and other comparison groups; A3 found through parents or not; A4 theory test in parts; A5 other characteristics in place of risk.
- **Added after the audit (05b_after_audit.py):** C2 information against the control group alone, first and later; C4 girls against boys with the same controls for both, as the authors' Table A7 (own -0.7, p = 0.45; gap +3.8, p = 0.002); C6 the difference between the halves by risk, and the two indexes of the wish to meet expectations.
- **Table numbers.** Tables 1 to 6 and A1 to A9 are those of the 2020 working paper. O4 and O7 are those of the package.
- **Table of hours.** 0 and 10 hours are joined, because very few people chose them in one group.
- **Raw data** are not in the repository. They hold answers of single people aged 14 to 17. R18_SOURCE names the folder.

## Deviations from the locked plan and from the rules
- The plan says that people were asked how many hours they "would work". The survey asked how many they "would like to work" (audit A1).
- **Search for papers (AUTOMATION, step 2).** Six of the ten papers had no checked authors or journal when the paper was chosen, most packages were not opened, and several titles do not touch the theory. We added the citations after the audit. Data access, size and licence of those rows are still unconfirmed (audit A7).
- **Order of theory and paper.** A first idea was dropped because the authors' code tests it (Table O4). So the final theory was written after we had read the package. It was still locked before any estimate.
