## Steps

### Get the paper and the data

The paper is in the [Review of Economic Studies](https://restud.com/wp-content/uploads/2024/08/Main.pdf). Find the number to match first: online appendix Table A2, column 1. It is 0.049, with a standard error of 0.011 and 205,201 people. Inside a country, people whose ancestors herded more disapprove of abortion a little more.

Then download the author's package from [Zenodo](https://zenodo.org/records/11491850). It is free, needs no account and is 232 MB (megabytes). You need one file from it, `WVS.dta`. It holds answers from the World Values Survey, matched by the language spoken at home to a historical record of how each group once lived.

```python
import numpy as np, pandas as pd
from scipy.stats import t as student

with pd.io.stata.StataReader("WVS.dta") as r:
    d = r.read(convert_categoricals=False); label = r.variable_labels()
view, herd, tongue = "std_abortion_disapproval", "std_herding", "ethnologue_name"
d = d.dropna(subset=[view, "age", "female"])
print(len(d), d[tongue].nunique())                               # 205201 138
```

### Compare people inside one country

Countries differ in law, religion and wealth. So take each country's average away from both columns, and compare only what is left.

People who speak the same language share one herding score. They are not separate evidence about herding, so the standard error adds them up by language.

```python
flags = [c for c in d if c.startswith("country_fe_")]
d["country"] = d[flags].idxmax(axis=1).map(lambda c: label[c].split("==")[1])
d = d[["country", tongue, view, herd]].astype({view: float, herd: float})
def fit(s):
    x, y = [s[c] - s.groupby("country")[c].transform("mean") for c in (herd, view)]
    b = (x * y).sum() / (x * x).sum()                            # the slope inside countries
    e = (x * (y - b * x)).groupby(s[tongue]).sum()               # one sum for each language
    n, k, g = len(s), s["country"].nunique() + 1, s[tongue].nunique()
    se = np.sqrt((e ** 2).sum() * g / (g - 1) * (n - 1) / (n - k)) / (x * x).sum()
    return f"{b:.3f} {se:.3f} {2 * student.sf(abs(b / se), g - 1):.3f}"     # estimate, standard error, p-value
```

### Match the number

```python
print(fit(d))                                                    # 0.049 0.011 0.000
```

| Link between ancestral herding and disapproval | Ours | Paper |
|---|---|---|
| Estimate | 0.049 | 0.049 |
| Standard error | 0.011 | 0.011 |
| People | 205,201 | 205,201 |

Both columns are in standard deviations, so 0.049 is a small link.

### Find the countries that carry it

A country adds to this estimate only if its language groups have different herding scores. Measure how much each one adds.

```python
x = d[herd] - d.groupby("country")[herd].transform("mean")
share = (x ** 2).groupby(d["country"]).sum() / (x ** 2).sum()
print(share.nlargest(3).round(2).to_dict())                      # {'South Africa': 0.58, 'Kazakhstan': 0.19, 'Ethiopia': 0.05}
```

South Africa and Kazakhstan hold 6% and 1% of the people, and 58% and 19% of the comparison.

### Leave them out

```python
print(fit(d[d["country"] != "South Africa"]))                    # 0.028 0.015 0.055
print(fit(d[~d["country"].isin(["South Africa", "Kazakhstan"])]))           # 0.018 0.022 0.431
```

Without South Africa the estimate falls from 0.049 to 0.028, and it is no longer significant at the 5% level. Without both it is 0.018, and it could be zero.

Then write down what you learned. The number follows from the author's file, so [we grade it Exact]({{url:method}}). But it is not evidence from 96 countries. It rests mainly on two.

## What you need

- **Python** with pandas, numpy and scipy.
- **Space:** about 285 MB for the download and the one file you take out of it.
- **The full script:** [replicate.py](https://github.com/CozyParker/replication-series/blob/main/guides/replicate-herding-paper/replicate.py), which holds all the code on this page.

## Why South Africa weighs so much

People who speak Afrikaans at home have the highest herding score there. The historical record for their language is the Boers, as described around 1850. Speakers of the other languages score far lower. So the comparison inside South Africa is largely between Afrikaans speakers and everyone else, and those groups differ in much more than herding. This is our reading. We have not asked the author. [Our replication]({{url:ancestral-herding-abortion-views}}) has the details.

## Limits

- The guide rebuilds one column of one table.
- It starts from the author's finished file. It does not rebuild that file from the raw surveys.
- Leaving out both countries was our idea after seeing the result, not a check planned beforehand.

## Sources

- Becker, A. (2025), "On the Economic Origins of Concerns over Women's Chastity", Review of Economic Studies 92(4): 2303-2329. https://restud.com/wp-content/uploads/2024/08/Main.pdf.
- Becker, A. (2024), replication package, Zenodo. Licence: CC BY 4.0 (Creative Commons Attribution). https://zenodo.org/records/11491850. Not republished here.
- World Values Survey: Inglehart, R. and others (eds) (2014), World Values Survey: All Rounds, Country-Pooled Datafile Version. Madrid: JD Systems Institute. https://www.worldvaluessurvey.org/WVSDocumentationWVL.jsp
- Ethnographic Atlas: Murdock, G. P. (1967), Ethnographic Atlas, University of Pittsburgh Press, through D-PLACE (Database of Places, Language, Culture and Environment): Kirby, K. R. and others (2016), "D-PLACE: A Global Database of Cultural, Linguistic and Environmental Diversity", PLoS One 11: e0158391.

Claude, an AI (artificial intelligence) model, wrote the code and drafted this guide. No person has checked the numbers.
