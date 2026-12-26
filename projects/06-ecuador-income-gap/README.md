# From one dollar to fifty cents: income and sex in Ecuador

**Original analysis** · [Full notebook](notebook.ipynb) · [En español](README.es.md) · Survey statistics, decomposition, regression, causal caution

## The answer in short

For each dollar of labor income of the average man in Ecuador, the average woman has **50 cents**. Most of the difference is not in the hourly rate. It is in **who has a paid job**.

![Where the cents go between the average man and the average woman](figures/from_one_dollar.png)

## What the usual comparison misses

- **The size of the gap depends on who is counted.** It is 14% among people with earnings, 24% among all workers and 50% among all adults.
- **Equality per hour is an illusion.** Per hour worked, women receive 99 cents per dollar. But they have more education. With the same education and age, they earn **19% less**.
- **It is a floor, not a ceiling.** The gap is about half among the lowest incomes and almost disappears near the top.
- **It is widest with small children.** With a child under 6 at home, women have 34 cents per dollar of men, against 56 cents without minors.

![Education and hourly income by sex](figures/education_paradox.png)

![Gap by position in the income distribution](figures/sticky_floor.png)

## Why these numbers can be trusted

- They use the official microdata: 334,786 people in 104,738 households.
- Before any new result, the notebook reproduces INEC's published employment rates by sex, and their sampling error.
- All intervals respect the survey design, by resampling whole blocks and not individual people.
- The hourly gap was checked with a second method based on machine learning (18%).

## Limits

The survey shows associations at one moment, not causes. Income is self-reported. The unexplained 19% is not a direct measure of discrimination, because experience and other factors are not observed.

**Source:** INEC, ENEMDU annual 2025, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The calculations are my own and do not represent INEC. To download the data: `python scripts/download_enemdu.py`.
