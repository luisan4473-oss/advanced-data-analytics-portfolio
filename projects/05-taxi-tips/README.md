# Who decides the tip: the passenger or the screen?

**Original analysis** · [Full notebook](notebook.ipynb) · [En español](README.es.md) · Data forensics, behavioral analysis, label auditing

## The answer in short

**64% of card tips in New York taxis are, to the cent, what a 20, 25 or 30% button would charge.** The screen shapes most tips, at any hour and on any type of trip.

![Distribution of tips as a share of the bill](figures/tip_spikes.png)

## How the buttons were found

The data does not say who pressed a button. But machines round, and each payment company rounds differently: one to the nearest cent, the other down to a multiple of 5 cents. That leaves a fingerprint.

As a control, I ran the same test with percentages that have no button. They match only 0.3% of the time.

![Cents of difference from an exact 20%, by vendor](figures/rounding_fingerprint.png)

## What it means

- **The "20%" button is really 22% of the fare**, because it also applies to taxes, surcharges and tolls. That is about 10% of all button tips.
- **One cent can fool a model.** If a "generous" tip is defined as 20% or more, rounding turns thousands of 20% tips into 19.9%. A model then reaches an AUC of 0.75. With the label corrected it drops to 0.53, close to a coin flip.

![Model performance before and after correcting the label](figures/label_trap.png)

## Limits

Buttons are inferred from exact amounts, not observed. The analysis shows how people use these buttons, not what they would tip with different ones. That question needs an experiment, as discussed in [Haggag and Paci (2014)](https://www.aeaweb.org/articles?id=10.1257/app.6.3.1). Cash tips are not recorded.
