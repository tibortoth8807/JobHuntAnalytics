# JobHuntAnalytics

**251 job applications, one job search, real data.** I lost my job in November 2026 and logged my search. This repository asks what the log can and cannot tell me about where to put my time.

[![A city at night where every window is one job application and the lit ones led to a talk](docs/city.png)](https://tibortoth8807.github.io/JobHuntAnalytics/)

**[Walk through the city](https://tibortoth8807.github.io/JobHuntAnalytics/)**: every window is one application, and the light is on where it led to a talk. Rebuild it by role, source or month, in English, Hungarian or German.

![Talk rate per role group](docs/charts/roles.png)

## What I found

| Question | Answer |
|---|---|
| How many applications led to a talk? | 39 of 251 (16%). For external companies 23 of 209 (11%, 95% interval 7–16%) |
| And how many got an invitation of any kind? | 44 of 251 (18%); external 28 of 209 (13%). This also counts calls that were booked, cancelled or never took place |
| Which roles respond? | .NET and industrial roles: 14 of 74 (19%). All other external roles: 9 of 135 (7%) |
| Is that difference real? | Probably (Fisher's exact test, p = 0.011), but I picked the groups after seeing the data, so it is a lead to check on new applications, not proof |
| Which source works best? | Recruiters, 4 of 11. With 11 cases the interval runs from 15% to 65% |
| Why do processes stop after a talk? | Missing hands-on experience, 10 of 30. A coding or theory test ended 3 |

![First talks per month](docs/charts/monthly.png)

## What the data cannot say

- **The log is incomplete.** Many one-click and early internal applications were never logged, so the true response rate is lower.
- **The former employer looks better than it was.** There I logged mostly the applications that led to a talk. Rates are therefore compared for external companies only.
- **Some processes are still open.** Recent applications have had less time to get an answer.
- **One person, one market.** This describes my search, not the job market.

## Run it

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest
python -m jobhunt.charts         # charts of this README
python -m jobhunt.export         # star schema for Power BI and SQLite
python -m jobhunt.site           # the web page, open site/index.html
jupyter notebook notebooks
```

## Structure

| Path | Content |
|---|---|
| `data/` | The anonymised data and its [dictionary](data/README.md) |
| `src/jobhunt/` | Anonymising, checks, statistics, charts, export, web page |
| `notebooks/` | `01_funnel` is the analysis, `02_next_questions` is open work |
| `sql/` | Queries on the star schema |
| `powerbi/` | Measures and model for the report |
| `tests/` | Statistics, data rules, and a check that only safe columns are published |

## Privacy

Company names, job titles, contacts, notes, salaries and exact dates are not in this repository. `jobhunt.anonymize` removes them, `.gitignore` blocks the raw file, and a test fails if an unexpected column appears.
