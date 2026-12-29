# When do Ecuadorians buy a car? Testing five popular seasons

**Original analysis** · [Full notebook](notebook.ipynb) · [En español](README.es.md) · Seasonality, hypothesis tests, open data, campaign planning

## The answer in short

Of five popular sales seasons, only one appears in the national data: **the end of the year, thanks to November**. A stronger pattern happens every month: **28% of cars are bought in its last three days**.

![Five seasons against the months around them](figures/five_seasons.png)

## Background

In 2024, during my university practice at Diners Club, I worked on a plan to improve the use of vehicle financing. That project proposed five purchase seasons, estimated that customers renew their vehicle about every three years, and designed an email and call-center plan by segment.

Its data are internal and are not used here. This is a new, independent test of the same ideas with public data on almost one million cars.

## What I found

- **November is 15% above the months around it**, every year. March, December on the Coast and May in the Highlands do not stand out. February is low for cars above $40,000.
- **It holds for people, not only for companies.** Companies buy about one in five of these cars. Without them, November is still 13% higher, but November and December together are not clearly above the rest.
- **The strongest March was a tax.** In March 2024 purchases rose 67% before a VAT increase. Including that year would create a false season of +11%.
- **The calendar helps little to forecast.** It reduces the error from 7.9% to 6.9%.

![Cars bought by day of the month](figures/end_of_month.png)

## What I would do

1. Contact customers early in the month, so the credit is ready before the last days.
2. Put the largest campaign in November.
3. Test the other dates with a control group before paying for them again.

## Limits

These are all cars for private use in the country, and one bank's customers can behave differently. The data do not show credit, children or how often a person renews a vehicle.

**Data:** [SRI, new vehicle records](https://www.sri.gob.ec/datasets), 2018 to October 2026. The calculations are my own and do not represent SRI or Diners Club. To download: `python scripts/download_vehicles.py`.
