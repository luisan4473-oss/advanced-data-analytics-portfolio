# Data analysis that ends in a decision

**[Luis Figueroa](https://github.com/luisan4473-oss)** · Data analytics in Ecuador · [Google Advanced Data Analytics Certificate](https://www.coursera.org/account/accomplishments/specialization/L8Z91NNDC7IV) · [LinkedIn](https://www.linkedin.com/in/luis-figueroa-240b14271/) · [Versión en español](README.es.md)

[![tests](https://github.com/luisan4473-oss/advanced-data-analytics-portfolio/actions/workflows/tests.yml/badge.svg)](https://github.com/luisan4473-oss/advanced-data-analytics-portfolio/actions/workflows/tests.yml)

I have worked with data in telecom, pharma and financial services. This portfolio has ten projects, a game and an interactive campaign board. Each project asks the question that comes after a good score: **can we trust it, and what should we do with it?**

[**Visit the portfolio site**](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/) · [Campaign board](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/kpi/) · [Game](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/play/)

| [![Campaign board](docs/board.jpg)](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/kpi/) | [![The game](docs/game.jpg)](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/play/) |
|---|---|
| **[How will the month end?](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/kpi/)** Move the day and see where each campaign is heading. Simulated data. | **[Would you ship it?](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/play/)** Judge five launch proposals with real models and get scored. |

## Start with these three

### [The retention list arrives too late](projects/07-telecom-offers)

In a file of 51,047 phone customers, churn jumps from 15% to 45% between months nine and eleven. The file has more churners than real life, but the jump is what matters. At month nine, a risk model flags almost nobody. The offer has to follow the calendar, and be tested with a control group.

![Churn by months as a customer](projects/07-telecom-offers/figures/first_year_cliff.png)

### [From one dollar to fifty cents](projects/06-ecuador-income-gap)

For each dollar of labor income of the average man in Ecuador, the average woman has 50 cents. With the official survey, I follow where each cent goes. Most are lost before anyone sets a salary, in access to paid work.

![Where the cents go](projects/06-ecuador-income-gap/figures/from_one_dollar.png)

### [The perfect model that should not be used](projects/03-tiktok-claims)

A text classifier reaches 100% accuracy. I took each sentence apart and found that it learned how sentences begin, not what they say.

![Performance with each part of the sentence](projects/03-tiktok-claims/figures/framing_vs_statement.png)

## All projects

**From problems I have worked on**

| Project | Question | Main finding |
|---|---|---|
| [**7. Telecom retention offers**](projects/07-telecom-offers) (original analysis) | Who should get an offer, and when? | The risk list arrives late: churn jumps from 15% to 45% in two months, and a real experiment shows how hard it is to prove that an offer works |
| [**8. Car-buying seasons in Ecuador**](projects/08-vehicle-seasons) (original analysis) | When should a bank offer vehicle financing? | Of five popular seasons, only the end of the year holds. The last three days of each month bring 28% of purchases |
| [**9. Supplier payments**](projects/09-supplier-payments) (original analysis) | How much cash will next month need? | Season, history and open invoices lower the error from 24% to 14% |
| [**10. Campaign projection**](projects/10-campaign-projection) (simulated data) | On day 10, how will the month end? | Projecting each campaign finds 83% of the problems on day 10. [Try the board](https://luisan4473-oss.github.io/advanced-data-analytics-portfolio/kpi/) |

**Questions I wanted to answer**

| Project | Question | Main finding |
|---|---|---|
| [**6. Income and sex in Ecuador**](projects/06-ecuador-income-gap) (original analysis) | Where does the income gap between women and men come from? | The average woman has 50 cents per dollar of the average man, mostly because of access to paid work |
| [**5. Taxi tips**](projects/05-taxi-tips) (original analysis) | Who decides the tip, the passenger or the screen? | 64% of card tips match a button to the cent, and one cent of rounding can fool a model |

**Cases from the certificate**

| Project | Question | Main finding |
|---|---|---|
| [**1. Employee retention**](projects/01-employee-retention) (capstone) | Why do people leave, and who is next? | Three readable rules find 92% of leavers, almost as many as gradient boosting |
| [**2. Waze churn**](projects/02-waze-churn) | Can we predict which users will leave? | Contacting 20% of users reaches 44% of churners, but the best predictor has a timing problem |
| [**3. TikTok claims**](projects/03-tiktok-claims) | Is a video a claim or an opinion? | A 100% accurate model that should not be deployed, and the test that proves it |
| [**4. New York taxi fares**](projects/04-nyc-taxi-fares) | Can we quote a fare before the trip? | Removing a hidden leak lowers R² from 0.86 to 0.66. An honest price range still works |

The first group is inspired by my work but uses only public or simulated data, never a company's internal data.

## Skills shown

- **Statistics:** survey design and weights, decomposition, hypothesis tests, bootstrap intervals, survival analysis, power analysis for A/B tests
- **Forecasting:** seasonality tests, backtesting month by month, month-to-date projections, budgets with a reserve
- **Machine learning:** logistic regression, decision trees, random forest, gradient boosting, text classification, quantile regression with conformal calibration
- **Judgment:** leakage detection, data plausibility checks, cost-based thresholds, simple baselines, clear limits
- **Engineering:** reusable Python package, unit tests, continuous integration, reproducible notebooks, models exported to the browser
- **Tools:** Python, pandas, scikit-learn, statsmodels, SciPy, matplotlib, Jupyter, pytest, Git, GitHub Actions, JavaScript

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
docs/           the portfolio site, the game and the campaign board: static pages with no build step
scripts/        downloads public data, exports the data of the game and the board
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
python -m http.server -d docs   # the site, at http://localhost:8000
```

## About the data and the cases

The business cases and datasets of projects 1 to 5 come from the certificate. The companies' data for Waze and TikTok is synthetic, Salifort Motors is fictional, and the taxi trips are a sample of public New York City records. The course's solution notebooks are **not** included here. Where I compare against the course's approach, the text says so.

Project 8 uses SRI's new vehicle records (Ecuador), project 9 the spending data of Montgomery County, Maryland, and project 10 simulated data. Project 7 uses Cell2Cell (Duke University) and the Orange Belgium churn experiment (Verhelst et al., CC BY-NC-ND). Project 6 uses the official ENEMDU 2025 microdata of INEC, Ecuador's statistics office (CC BY 4.0).

Code under the [MIT license](LICENSE). The datasets are not part of this repository.
