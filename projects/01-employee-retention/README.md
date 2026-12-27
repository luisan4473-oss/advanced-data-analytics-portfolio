# Employee retention at Salifort Motors

**Capstone project** · [Full notebook](notebook.ipynb) · [En español](README.es.md) · Classification, survival analysis, cost-based decisions

## The answer in short

People leave for three different reasons, and **three simple rules find 92% of them**. HR does not need a black-box model to act.

![Turnover by risk group](figures/risk_segments.png)

| Group | Who they are | Share of leavers | Suggested action |
|---|---|---|---|
| **Disengaged** | 2 projects, low hours, low satisfaction | 42% | Review role and workload in the first three years |
| **Burned out** | Very low satisfaction, usually 6 or 7 projects | 26% | Cap projects at five |
| **High performers** | 5+ years, top evaluations, long hours | 24% | Career conversation before year five |

## What makes this analysis different

- **Duplicates were inflating the results.** One row in five is an exact copy. If they stay in, 29% of the test set has already been seen in training and the share of missed leavers looks half as large as it is.
- **Averages hide the story.** Turnover is high at both ends of workload, so correlations look weak and logistic regression finds only 18% of leavers.
- **The simple option was tested against the complex one.** On unseen data:

| | Recall | Precision |
|---|---|---|
| Gradient boosting | 93% | 98% |
| Three readable rules | 92% | 95% |

![Hours and satisfaction of people who stayed and left](figures/three_groups_of_leavers.png)

## Limits

This is public practice data with unusually clean patterns. The findings are associations, so the actions should start as a pilot with a comparison group. A risk score should open a conversation, never justify a decision against someone.
