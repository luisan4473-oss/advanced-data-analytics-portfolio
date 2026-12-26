# Advanced Data Analytics Portfolio

**Luis** · Google Advanced Data Analytics Certificate · [Versión en español](README.es.md)

Five projects and a game. They start from the certificate's business cases and data, and ask the question that comes after a good score: **can we trust it, and what should we do with it?**

| Project | Question | Main finding |
|---|---|---|
| [**1. Employee retention**](projects/01-employee-retention) (capstone) | Why do people leave, and who is next? | Three readable rules find 92% of leavers, almost as many as gradient boosting |
| [**2. Waze churn**](projects/02-waze-churn) | Can we predict which users will leave? | Contacting 20% of users reaches 44% of churners, but the best predictor has a timing problem |
| [**3. TikTok claims**](projects/03-tiktok-claims) | Is a video a claim or an opinion? | A 100% accurate model that should not be deployed, and the test that proves it |
| [**4. New York taxi fares**](projects/04-nyc-taxi-fares) | Can we quote a fare before the trip? | Removing a hidden leak lowers R² from 0.86 to 0.66. An honest price range still works |
| [**5. Taxi tips**](projects/05-taxi-tips) (original analysis) | Who decides the tip, the passenger or the screen? | 64% of card tips match a button to the cent, and one cent of rounding can fool a model |

## Play: would you ship it?

[![First case of the game](docs/preview.jpg)](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/)

[**Open the game**](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/). Five launch proposals built on these projects. Inspect the evidence, try the real models in your browser, and decide with a probability. At the end you are scored like a model: by how calibrated you are. Available in English and Spanish.

## A look inside

![Hours and satisfaction of employees who stayed and left](projects/01-employee-retention/figures/three_groups_of_leavers.png)

## Skills shown

- **Statistics:** hypothesis tests, bootstrap intervals, survival analysis, power analysis for A/B tests
- **Machine learning:** logistic regression, decision trees, random forest, gradient boosting, text classification, quantile regression with conformal calibration
- **Judgment:** leakage detection, data plausibility checks, cost-based thresholds, simple baselines, clear limits
- **Engineering:** reusable Python package, unit tests, continuous integration, reproducible notebooks, models exported to the browser

## How each project is organized

Each folder has a one-page **README** for decision makers and a **notebook** with the full analysis. The work follows the PACE framework from the certificate:

| Stage | Where to see it |
|---|---|
| **Plan** | The business question at the start of each notebook |
| **Analyze** | Data quality checks and exploration |
| **Construct** | Baselines, models and validation |
| **Execute** | Test results, recommendations and limits |

```
projects/       one folder per project: README, notebook, figures
docs/           the game: a static page with no build step
scripts/        exports the trained models for the game
src/adaport/    shared code: loading, features, evaluation, plotting
tests/          unit tests, including proof that the taxi features do not leak
data/           where to get the datasets
```

## Run it

Requires Python 3.11 or later and the [data files](data/README.md).

```bash
pip install -e ".[dev]"
pytest
jupyter notebook projects/
python -m http.server -d docs   # the game, at http://localhost:8000
```

## About the data and the cases

The business cases and datasets come from the certificate. The companies' data for Waze and TikTok is synthetic, Salifort Motors is fictional, and the taxi trips are a sample of public New York City records. The course's solution notebooks are **not** included here. Where I compare against the course's approach, the text says so.

Code under the [MIT license](LICENSE). The datasets are not part of this repository.
