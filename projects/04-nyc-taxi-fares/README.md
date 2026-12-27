# New York taxi fares

[Full notebook](notebook.ipynb) · [En español](README.es.md) · Regression, leakage-free features, prediction intervals

## The answer in short

On known routes, a fare can be quoted before the trip with an average error of **$2.22** and a range that holds 92% of the time. On new routes it should not be quoted at all.

![Quoted range and actual fare](figures/fare_ranges.png)

## What makes this analysis different

- **It finds and fixes a leak.** Computing route averages before splitting the data lets each test trip influence its own prediction. Without the leak, R² falls from 0.86 to 0.66. An [encoder with unit tests](../../src/adaport/features.py) brings it back to 0.74 honestly.
- **It is tested on the future.** Trained on January to August, evaluated on November and December.
- **It gives a range.** The 90% range contained the real fare in 89.6% of the test trips.
- **It shows where it fails.** On routes never seen before (9% of trips) the error is four times larger and the range holds only 66% of the time.

![Effect of the leak](figures/leakage.png)

| Model (November and December) | Average error | Within $3 |
|---|---|---|
| Median fare of the route | $3.36 | 72% |
| Linear regression, route features | $3.20 | 68% |
| **Gradient boosting** | **$2.85** | **72%** |

## Recommendations

1. Show a price range on known routes.
2. On new routes, use the meter or the distance from a map service.

## Limits

About 22,000 trips from 2017, by zone and not by exact address. No weather, traffic or events.
