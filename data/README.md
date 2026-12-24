# Data dictionary: `applications.csv`

One row per application, as of 24 December 2026. 251 rows.

| Column | Meaning |
|---|---|
| `application_id` | Running number after shuffling; carries no order |
| `company_id` | Random code. The same company keeps one code |
| `channel` | `external`, or `former_employer` (internal moves and later applications there) |
| `role_group` | Grouped by hand from the job title |
| `source_group` | Where the job came from; `unknown` if it was not logged |
| `applied_month` | Month of the application; empty for 70 rows where it was not logged |
| `status` | `rejected`, `open`, `no_reply` (applied by 23 November, no movement since), `closed_other` |
| `invited` | Every talk or test, plus five cases where a call was booked, cancelled or never took place, or the next step was a form |
| `reached_talk` | At least one live talk or a test happened |
| `reached_round_2` | Reached, or was invited to, a second round |
| `first_talk_month` | Month of the first talk or test. `2026-08` stands for July or August |
| `stop_reason` | Why it ended, for closed processes that had a talk; from my notes |

Company names, job titles, contacts, notes, salaries and exact dates are left out.
