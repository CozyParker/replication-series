# Theory plan: r20_singh_2024

Drafted by Claude on 30 December 2026 and locked before any estimate was run. No person has checked it.

## Theory
Bending the numbers is a habit that groups share. Teachers of neighbouring schools meet, share a supervisor and hear what others do. So where one school helps its pupils with a test, the schools next to it do so too.
Source of the idea: Glaeser EL, Sacerdote B, Scheinkman JA. Crime and Social Interactions. Quarterly Journal of Economics 111(2):507-548, 1996. Citation confirmed; the text was not read. There, crime differs more between places than single choices would explain. The step to schools and tests is ours.
What the author of our paper did: in the parts we read, he relates cheating to private schools, class size, share of girls and inspections, one school at a time. We saw no test of likeness between neighbours.
Rival views: (1) each teacher decides alone; then odd classes are spread as by chance. (2) Neighbouring schools are alike in other ways, such as real learning or class size; then tablet schools of one cluster are as alike as paper schools.
What would count against the theory: paper schools in one cluster are no more alike than chance makes them, or no more alike than tablet schools.

## Data
Schools with data in the author's file of classes. Kind of test: the one that was given. Cluster: the author's group of neighbouring schools. Only clusters with two or more schools of that kind.
Flag: the author's flag for odd classes (his "cluster 4") in at least one of the three subjects.
Sameness: the author's index of how alike the answers in a class are, averaged over the subjects.
Strata: private or government, times thirds of the number of tested pupils in the class (cut points over all schools). All measures are taken as the difference from the mean of the school's stratum within its kind of test.
Likeness: the average product over all pairs of schools in the same cluster, divided by the variance. 0 = as by chance, 1 = always the same.

## Test
T1 (main): likeness of the flag among paper schools. The p-value comes from 9,999 shuffles of schools over clusters within strata, two-sided. Prediction: above zero.
T2 (main): likeness of sameness among paper schools minus that among tablet schools, with an interval from 9,999 redraws of whole clusters. Prediction: above zero.
T3: T1 with shuffles within block (mandal) and private or government: is it the cluster, or the wider area?
T4: T1 for each subject; and T1 for sameness.
T5: T2 with the class's average score, and with the flag.
T6: T1 without the schools that were moved by the village rule.
T7: T1 for pairs of two government schools, and pairs of a government and a private school. A habit passed on by a shared supervisor should show among government schools.
T8: within a school: how alike are the flags in the three subjects? Compared with likeness between schools.
T9: clusters where every paper school, or none, is flagged, against the number that chance gives.

## Decision
- Supported: T1 is above zero with p < 0.05, and the 95% interval of T2 is above zero.
- Mixed: only one of the two holds, and the other does not point clearly the other way.
- Contradicted: T1 is below zero with p < 0.05, or the interval of T2 is below zero.
- Not supported: everything else.
The smallest likeness that T1 could find with 80% power (2.8 x the standard deviation of the shuffles) is reported. T3 to T9 do not change the verdict.
