# How much money will next month's suppliers need?

**Original analysis** · [Full notebook](notebook.ipynb) · [En español](README.es.md) · Time series, backtesting, budgeting, decisions under uncertainty

## The answer in short

Using last month as next month's budget misses by 24% on average. Combining the season, the history and **the invoices still open** lowers the error to 14%, and halves the idle money for a similar shortfall.

![Average error of each method](figures/methods.png)

## Background

The project is inspired by work I did in a pharmaceutical company: projecting the next month's supplier payments. Company data are private, so I use $2.47 billion in real payments from a public health department in the United States.

## What I found

- **There is a rhythm.** June, the end of the fiscal year, is 35% above the average month.
- **Simple goes far.** The average of 12 months adjusted by season misses by 17% and fits in a spreadsheet.
- **Open invoices are the best clue**, and finance teams already have them.
- **A better forecast frees cash.** With a reserve meant to cover eight of ten months, idle money falls from $7.0 to $3.5 million per month.

![Budget with reserve against real payments](figures/budget.png)

## Limits

The reserve covered 74% of the months, not the 80% it was meant to, so I would choose a higher level in practice. The method transfers to other companies, the numbers do not. Large one-time payments still need a manual review.

**Data:** [Montgomery County, Maryland, County Spending](https://data.montgomerycountymd.gov/d/vpf9-6irq), 2013 to 2026. To download: `python scripts/download_payments.py`.
