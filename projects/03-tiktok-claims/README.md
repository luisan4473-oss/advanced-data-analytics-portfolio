# Claims and opinions on TikTok

[Full notebook](notebook.ipynb) · [En español](README.es.md) · Text classification, model auditing, stress testing

## The answer in short

The text classifier reaches **100% accuracy and should not be deployed**. It learned how sentences begin, not what they say.

![Performance using only the framing or only the statement](figures/framing_vs_statement.png)

## How I found out

Transcripts follow a pattern: *"someone read online that* **the statement***"*. I separated the framing from the statement and trained on each part alone.

- Framing only: ROC AUC **1.00**, even with framings the model had never seen.
- Statement only: ROC AUC **0.50**, the same as a coin flip.
- 315 of the 322 statements appear **both** as a claim and as an opinion.

With the same statement, changing only the introduction moves the claim probability from 92% to 3%.

## A one-line rule is almost as good

In this data, "10,000 views or more" detects 99.3% of claims with no false alarms. It only works after a video has spread, so it is a safety net and not prevention.

![Views by class](figures/views_by_class.png)

## Recommendations

1. Do not deploy the text model.
2. Use the views rule to prioritize videos that are already spreading, after checking it on real data.
3. Label real transcripts and test on topics and phrasings the model has never seen.

## Limits

The transcripts and engagement figures are synthetic, which is exactly why the perfect score means so little.
