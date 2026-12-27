# User churn at Waze

[Full notebook](notebook.ipynb) · [En español](README.es.md) · Hypothesis testing, model comparison, experiment design

## The answer in short

The data supports a **ranking of users to contact, not an early-warning system**. Contacting the riskiest 20% reaches 44% of churners, 2.2 times better than random.

![Share of churners reached by share of users contacted](figures/cumulative_gain.png)

## What makes this analysis different

- **More modeling does not help.** A logistic regression with two variables scores the same as gradient boosting with all of them (ROC AUC 0.75).
- **The best predictor has a timing problem.** Active days are counted in the same month as the churn, so low activity is partly a consequence of leaving. Without those counts the score falls to 0.61.
- **The data has a physical impossibility.** Half of the users average more than 120 km/h over a whole month, and 1,024 users drove kilometers without a single driving day.
- **It ends in a decision.** An A/B test on the riskiest 20% needs 2,432 users per group to detect a 10% relative reduction in churn. With all users it needs 6,988.

![Model comparison](figures/model_comparison.png)

## Recommendations

1. Collect activity from one month and churn from the next, then rebuild the model.
2. Check how distance and driving time are recorded.
3. Meanwhile, run the retention experiment on the riskiest 20%.

## Limits

The data was created for the course and covers one month. It says nothing about why users leave.
