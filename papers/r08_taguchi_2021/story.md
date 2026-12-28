# How we chose our second paper

Drafted by Claude, approved by Varun Singoor, 2026-12-28.

Our first replication matched the published number exactly. Then we took out one country, and most of the result went away. It rested on Brazil, and mainly on nine power companies recorded again year after year. The theory we had added was not supported either.

## Start with theories, not papers

So the second round began with theories. We wrote down four, each with a way to be wrong.

| Theory | It is wrong if |
|---|---|
| Rural roads work by shortening the trip to work | Farm workers leave farming just as often far from towns as near them |
| Men leave the farm and women take it over | Women's share of farm work does not rise where roads arrive |
| Development banks replace local credit | Bank support matters just as much where local lending is deep |
| Small savings rates block interest rate cuts | Cuts reach borrowers equally whether the rate gap is wide or narrow |

We kept all four, and looked for papers that could test them.

## Fifteen papers, five left

We compared 15 papers. Most fell for practical reasons: the data costs money, the text is not free, or we could not confirm how to get the data. Five were left. We scored them on data access, fit with a theory, how well the sample can be rebuilt, statistical soundness and speed.

The best-known one was Asher and Novosad (2020), on rural roads in India. It scored 73 out of 100. We rebuilt its sample from public village data and got 16,199 villages, where the paper has 11,432. Its main outcome, the share of workers in farming, is not in those files.

The winner scored 80. Taguchi and Yasumura (2021) is less famous, and statistically weaker. But its data is free, and our copy came within 25 projects of its 8,161. It finds that infrastructure projects backed by a development bank are larger. Its main estimate implies about 17%.

## The suspicion

Then the first replication came back to us. Among the bank-backed records, the most repeated names were again Brazilian power companies. One appeared 20 times. So the question was ready: does the gap survive when each project counts once?

## What happened

It does. In our data the gap is about 24%, and with each project counted once it is 29%. Our suspicion was wrong. The result is not strong, though. If each country's own average is removed as well, the gap could be chance (p = 0.11).

The surprise was somewhere else. The paper's equation uses project size in dollars. But its results by sector match ours almost exactly when we use the log of size, and not in dollars. On the log scale, 0.157 does not mean 17%. This is our inference, and we have not asked the authors.

Our own theory failed again. We expected development banks to matter most where local lenders are weak. The data does not show it.

## What we take from it

- A strong suspicion is still only a suspicion. We wrote the check down first, and it went against us.
- The thing to question was not the sample. It was the unit.
- Two theories tested, two not supported. We report both.

[Read the full replication]({{url:development-banks-project-size}}), or [follow the steps yourself]({{url:replicate-development-bank-paper}}).
