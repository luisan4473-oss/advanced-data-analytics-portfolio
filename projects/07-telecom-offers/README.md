# Who should get the offer? Churn, upgrades and a real experiment

**Original analysis** · [Full notebook](notebook.ipynb) · [En español](README.es.md) · Churn prediction, uplift, experiment design, decision economics

## The answer in short

Predicting who will leave is the easy part. The profitable offer depends on three other things: **arriving on time, costing little and being tested against a control group**.

![Churn by months as a customer](figures/first_year_cliff.png)

## What I found

- **The risk list arrives late.** Churn goes from 15% at nine months to 45% at eleven. At nine months, only 1% of customers on a first handset are on the model's list of the riskiest 20%. A calendar rule works better for upgrades.
- **The file exaggerates the level, not the jump.** It has extra churners, as teaching data often does. At a realistic 2% of churn a month, the jump would be from about 0.9% to 3.9%.
- **Gifts rarely pay.** Even for the riskiest 10%, an offer that saves one in five leavers can cost about $6.50 per customer contacted.
- **An upgrade seems to buy a year, not loyalty.** Customers with a recent handset have 43% lower odds of leaving, and the difference fades in about a year.
- **The real experiment was too small.** Orange Belgium's offer reduced churn from 3.6% to 3.4%, a difference that may be chance. A reliable answer needed about 140,000 customers, not 11,896.

![Churn by age of the handset](figures/handset_age.png)

![Customers saved by share contacted, with intervals](figures/who_to_save.png)

## What I would do

1. Contact customers on a first handset at nine or ten months.
2. Offer an upgrade with a new contract, not a gift.
3. Keep a random control group in every campaign, with its size decided in advance.

## Limits

- No public file I found records which promotion each customer received and accepted, so the project says when and to whom, **not which promotion**.
- The upgrade result is an association. People who plan to leave do not renew.
- The money calculations assume 2% monthly churn and 12 months of revenue per saved customer. The notebook shows other values.

**Data:** Cell2Cell (Duke University teaching case, 51,047 customers) and [Orange Belgium](https://github.com/TheoVerhelst/Churn-Uplift-Dataset-Paper) (Verhelst et al., CC BY-NC-ND, 11,896 customers). No relation to either company. To download: `python scripts/download_churn.py`.
