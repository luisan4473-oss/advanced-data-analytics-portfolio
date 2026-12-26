# Day 10 of the month: how will the campaigns end?

**Original project with simulated data** · [**Open the interactive board**](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/kpi/) · [Full notebook](notebook.ipynb) · [En español](README.es.md) · Month-to-date KPIs, projections, simulation

## The answer in short

Dividing the gain so far by the days and multiplying by thirty is the usual way to project a month. On day 10 it misses by 3.9%, and on day 25 by even more. A projection that looks at **each campaign, its planned contacts and the sales still on their way** misses by 1.6% and 0.5%.

![Average error by day of the month](figures/errors.png)

## Background

It is inspired by work I did in telecommunications: projecting the gains of each segment from the current performance of campaigns to attract, keep, upgrade and retain customers. No public dataset that I found has that detail, so I built an **invented company** with known rules. The numbers do not describe any real company.

## What I found

- **It finds problems earlier.** On day 10 it detects 83% of the campaigns in trouble, against 73% for the shortcut.
- **By day 15 both find the same number.** The advantage is time to react.
- **Some sales disappear at the end of the month.** Of the acquisition sales from contacts in the last five days, 59% are registered in the next month.

## Limits

The method knows the type of rules behind the simulation, so with real data the advantage would probably be smaller. The project shows how and why it works, not how much a company would gain.
