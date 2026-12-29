# How we replicate a paper

Each replication asks one question: can the paper's main number be rebuilt from public data, and what does it depend on?

## Choosing the paper

The subject is monetary policy, gender studies or development economics. We start from a research area or a set of theories, compare the papers that fit, and choose one. A paper qualifies only if:

- its data is free to obtain, by download or by a free application
- it has one main estimate in one identifiable table
- its sample and variables are described well enough to rebuild without asking the authors
- the analysis runs on a laptop in free software
- the unit of analysis is a household, person, village, block or district. Projects compared across at least 40 countries also qualify, and so do national time series for monetary policy

## The steps

1. **Collect the data.** Every file is logged with its address, access date and checksum.
2. **Write down the logic.** What the estimate measures, what it assumes and what could be wrong with it are written and ratified before any estimation code.
3. **Write our own code.** We do not open the authors' replication package before comparing results, unless it is the only source of the data.
4. **Compare.** Our estimate, standard error and sample size go beside the published ones, and the match is graded.
5. **Stress the result.** We test what the estimate depends on and report the main limit beside the grade.
6. **Test one further theory.** We test a theory that the paper did not, and report the result even when it is negative.
7. **Publish.** The write-up, code and result tables go online together.

## The grades

{{grades}}

Standard errors follow the paper for the grade. Where clustering at the level of treatment variation gives a different answer, we report it beside the first. A Fail can be published too, if we can explain the difference.

A grade says whether the number can be rebuilt. It does not say that the paper's reading of the number is right, or that the link is causal.

## What we publish

- Estimates, aggregate tables and charts. Raw data and unit-level rows are never posted.
- A link to the original paper and a citation for every data source, with its licence.
- Differences from the paper, described as differences in data, sample or specification.

## The role of AI

Claude, an AI (artificial intelligence) model, writes the code and drafts the identification, theory and write-up files. A person chooses or approves the paper, ratifies the identification and theory files, and confirms the grade.

Every error we find in a study, by AI or a person, goes in the [reliability log]({{url:reliability-log}}), including errors found after publication.

## The macro tracker

Each post covers the latest release of one Indian indicator. Figures come from the official release, a copy of which is saved with its address and date. Claude drafts the text and the chart. A separate check then traces every number back to the saved release, and Varun approves the post before it is published.

Figures are shown as first published. When an agency revises an earlier month, the next post says so. A post is not rewritten when newer data arrives; a new one replaces it at the top of the page.
