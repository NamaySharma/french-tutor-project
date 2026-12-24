# Results: planner comparison (Step 2)

Generated 2026-12-24T18:43:56. Model: ministral-3b-2512 (both planners).

A run passes only if it has a valid plan and every code check is true. A run with no valid plan counts as failed. It is never counted as passed or left out.

Checks: minutes add up, fits the time, topic IDs exist, notebook unchanged. The agent also has lookups within the limit of 5.

## Summary by planner and request kind

| Planner, kind | Runs | Valid plans | Passed | Failed | Runs that crashed | Lookups | Lookup errors | Refused over limit | Format retries | Tokens in | Tokens out | Cost | Avg seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| workflow, normal | 12 | 12 | 8 | 4 | 0 | 36 | 0 | 0 | 0 | 19,863 | 2,548 | $0.00224 | 5.0 |
| workflow, messy | 9 | 9 | 7 | 2 | 0 | 27 | 0 | 0 | 0 | 14,913 | 1,975 | $0.00169 | 5.3 |
| agent, normal | 12 | 12 | 5 | 7 | 0 | 20 | 0 | 0 | 0 | 48,410 | 3,901 | $0.00523 | 6.7 |
| agent, messy | 9 | 9 | 2 | 7 | 0 | 5 | 0 | 0 | 0 | 20,002 | 2,068 | $0.00221 | 5.9 |
| workflow, all | 21 | 21 | 15 | 6 | 0 | 63 | 0 | 0 | 0 | 34,776 | 4,523 | $0.00393 | 5.2 |
| agent, all | 21 | 21 | 7 | 14 | 0 | 25 | 0 | 0 | 0 | 68,412 | 5,969 | $0.00744 | 6.3 |

## Code checks: workflow

Normal requests:

| Check | Runs that passed | Runs that failed or not checked |
|---|---|---|
| fits_time | 9 | 3 |
| minutes_add_up | 11 | 1 |
| notebook_unchanged | 12 | 0 |
| topic_ids_exist | 12 | 0 |

Messy requests:

| Check | Runs that passed | Runs that failed or not checked |
|---|---|---|
| fits_time | 7 | 2 |
| minutes_add_up | 8 | 1 |
| notebook_unchanged | 9 | 0 |
| topic_ids_exist | 9 | 0 |

## Code checks: agent

Normal requests:

| Check | Runs that passed | Runs that failed or not checked |
|---|---|---|
| fits_time | 12 | 0 |
| lookups_within_limit | 12 | 0 |
| minutes_add_up | 5 | 7 |
| notebook_unchanged | 12 | 0 |
| topic_ids_exist | 12 | 0 |

Messy requests:

| Check | Runs that passed | Runs that failed or not checked |
|---|---|---|
| fits_time | 9 | 0 |
| lookups_within_limit | 9 | 0 |
| minutes_add_up | 2 | 7 |
| notebook_unchanged | 9 | 0 |
| topic_ids_exist | 9 | 0 |

## Format and code checks, shown separately

A plan can be valid in format and still fail a code check. Each column counts runs.

| Planner, kind | Runs | No valid format | Valid format | Minutes don't add up | Doesn't fit the time | Topic ID not in syllabus | Over lookup limit | Passed all checks |
|---|---|---|---|---|---|---|---|---|
| workflow, normal | 12 | 0 | 12 | 1 | 3 | 0 | 0 | 8 |
| workflow, messy | 9 | 0 | 9 | 1 | 2 | 0 | 0 | 7 |
| agent, normal | 12 | 0 | 12 | 7 | 0 | 0 | 0 | 5 |
| agent, messy | 9 | 0 | 9 | 7 | 0 | 0 | 0 | 2 |

## Lookups per agent run, before and after the response-format fix

Before: the schema was sent on every agent call. After: the schema is sent only on the final plan call. The final plan call is counted in the agent's cost and time.

| Request | Kind | Before (runs 1, 2, 3) | After (runs 1, 2, 3) |
|---|---|---|---|
| 1 | normal | 2, 3, 2 | 3, 3, 3 |
| 2 | normal | 2, 1, 1 | 2, 2, 1 |
| 3 | normal | 3, 3, 3 | 1, 1, 1 |
| 4 | normal | 3, 3, 3 | 0, 3, 0 |
| 5 | messy | 3, 3, 3 | 0, 0, 2 |
| 6 | messy | 1, 2, 3 | 0, 0, 0 |
| 7 | messy | 3, 3, 2 | 1, 1, 1 |

Average lookups per agent run: before 2.48, after 1.19.

## Every run

| Planner | Request | Kind | Run | Valid plan | Passed | Failed checks | Failures | Lookups, in order | Cost | Seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|
| agent | 1 | normal | 1 | yes | no | minutes_add_up | none | get_level → get_review_items → get_session_history | $0.00065 | 6.89 |
| agent | 1 | normal | 2 | yes | yes | - | none | get_review_items → get_level → get_session_history | $0.00067 | 7.92 |
| agent | 1 | normal | 3 | yes | no | minutes_add_up | none | get_level → get_review_items → get_session_history | $0.00064 | 8.78 |
| agent | 2 | normal | 1 | yes | no | minutes_add_up | none | get_review_items → get_level | $0.00049 | 6.58 |
| agent | 2 | normal | 2 | yes | no | minutes_add_up | none | get_review_items → get_level | $0.00050 | 6.17 |
| agent | 2 | normal | 3 | yes | yes | - | none | get_review_items | $0.00035 | 7.72 |
| agent | 3 | normal | 1 | yes | no | minutes_add_up | none | get_session_history | $0.00028 | 5.51 |
| agent | 3 | normal | 2 | yes | no | minutes_add_up | none | get_session_history | $0.00028 | 6.37 |
| agent | 3 | normal | 3 | yes | no | minutes_add_up | none | get_session_history | $0.00028 | 5.53 |
| agent | 4 | normal | 1 | yes | yes | - | none | none | $0.00017 | 5.1 |
| agent | 4 | normal | 2 | yes | yes | - | none | get_level → get_progress → get_review_items | $0.00074 | 7.42 |
| agent | 4 | normal | 3 | yes | yes | - | none | none | $0.00018 | 5.87 |
| agent | 5 | messy | 1 | yes | yes | - | none | none | $0.00017 | 5.3 |
| agent | 5 | messy | 2 | yes | yes | - | none | none | $0.00017 | 5.24 |
| agent | 5 | messy | 3 | yes | no | minutes_add_up | none | get_level → get_progress | $0.00050 | 6.91 |
| agent | 6 | messy | 1 | yes | no | minutes_add_up | none | none | $0.00017 | 6.04 |
| agent | 6 | messy | 2 | yes | no | minutes_add_up | none | none | $0.00017 | 5.59 |
| agent | 6 | messy | 3 | yes | no | minutes_add_up | none | none | $0.00017 | 5.58 |
| agent | 7 | messy | 1 | yes | no | minutes_add_up | none | get_session_history | $0.00028 | 5.79 |
| agent | 7 | messy | 2 | yes | no | minutes_add_up | none | get_session_history | $0.00028 | 5.32 |
| agent | 7 | messy | 3 | yes | no | minutes_add_up | none | get_session_history | $0.00028 | 6.95 |
| workflow | 1 | normal | 1 | yes | no | fits_time | none | get_review_items → get_progress → get_mistakes | $0.00019 | 5.42 |
| workflow | 1 | normal | 2 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00018 | 4.79 |
| workflow | 1 | normal | 3 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00019 | 5.38 |
| workflow | 2 | normal | 1 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00017 | 4.62 |
| workflow | 2 | normal | 2 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00018 | 4.63 |
| workflow | 2 | normal | 3 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00018 | 5.01 |
| workflow | 3 | normal | 1 | yes | no | minutes_add_up | none | get_review_items → get_progress → get_mistakes | $0.00020 | 6.01 |
| workflow | 3 | normal | 2 | yes | no | fits_time | none | get_review_items → get_progress → get_mistakes | $0.00020 | 4.83 |
| workflow | 3 | normal | 3 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00019 | 5.09 |
| workflow | 4 | normal | 1 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00019 | 5.01 |
| workflow | 4 | normal | 2 | yes | no | fits_time | none | get_review_items → get_progress → get_mistakes | $0.00020 | 5.31 |
| workflow | 4 | normal | 3 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00019 | 4.33 |
| workflow | 5 | messy | 1 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00019 | 6.06 |
| workflow | 5 | messy | 2 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00019 | 6.16 |
| workflow | 5 | messy | 3 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00019 | 4.71 |
| workflow | 6 | messy | 1 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00019 | 4.98 |
| workflow | 6 | messy | 2 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00019 | 4.58 |
| workflow | 6 | messy | 3 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00019 | 6.11 |
| workflow | 7 | messy | 1 | yes | no | minutes_add_up, fits_time | none | get_review_items → get_progress → get_mistakes | $0.00019 | 5.2 |
| workflow | 7 | messy | 2 | yes | no | fits_time | none | get_review_items → get_progress → get_mistakes | $0.00019 | 4.91 |
| workflow | 7 | messy | 3 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00018 | 5.11 |

## Failures in detail

None.

## Findings

- The agent called get_session_history 9 times. 2 of those left out 'days', so the server used its default of 7 days. The notebook's last session was 9 days ago. This is recorded, not fixed.
- The server accepts unknown arguments without an error (checked with get_mistakes). Recorded, not fixed.

## Scores (from scoring.md, using scoring-key.md)

Score source: supplied in the user's message. The scorer is not recorded here. Claude Code did not score these plans. Each score is 0, 1 or 2. Normal = requests 1-4, messy = requests 5-7.

| Planner | Normal (1-4) | Messy (5-7) | Total |
|---|---|---|---|
| workflow | 7 | 2 | 9 |
| agent | 4 | 1 | 5 |

Per request (A / B mapped to planner by the key):

- Request 1: A = workflow 1, B = agent 1
- Request 2: A = workflow 2, B = agent 1
- Request 3: A = workflow 2, B = agent 1
- Request 4: A = agent 1, B = workflow 2
- Request 5: A = agent 1, B = workflow 1
- Request 6: A = agent 0, B = workflow 0
- Request 7: A = agent 0, B = workflow 1

