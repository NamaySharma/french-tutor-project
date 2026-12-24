# Results: planner comparison (Step 2)

Generated 2026-12-24T19:02:54. Model: mistral-small-2603 (both planners).

A run passes only if it has a valid plan and every code check is true. A run with no valid plan counts as failed. It is never counted as passed or left out.

Checks: minutes add up, fits the time, topic IDs exist, notebook unchanged. The agent also has lookups within the limit of 5.

## Summary by planner and request kind

| Planner, kind | Runs | Valid plans | Passed | Failed | Runs that crashed | Lookups | Lookup errors | Refused over limit | Format retries | Tokens in | Tokens out | Cost | Avg seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| workflow, normal | 12 | 12 | 12 | 0 | 0 | 36 | 0 | 0 | 0 | 20,007 | 2,644 | $0.00459 | 5.2 |
| workflow, messy | 9 | 9 | 9 | 0 | 0 | 27 | 0 | 0 | 0 | 15,021 | 1,734 | $0.00329 | 5.4 |
| agent, normal | 12 | 12 | 12 | 0 | 0 | 32 | 0 | 0 | 0 | 67,660 | 4,499 | $0.01285 | 8.6 |
| agent, messy | 9 | 9 | 9 | 0 | 0 | 17 | 0 | 0 | 0 | 40,819 | 2,550 | $0.00765 | 8.4 |
| workflow, all | 21 | 21 | 21 | 0 | 0 | 63 | 0 | 0 | 0 | 35,028 | 4,378 | $0.00788 | 5.3 |
| agent, all | 21 | 21 | 21 | 0 | 0 | 49 | 0 | 0 | 0 | 108,479 | 7,049 | $0.02050 | 8.5 |

## Code checks: workflow

Normal requests:

| Check | Runs that passed | Runs that failed or not checked |
|---|---|---|
| fits_time | 12 | 0 |
| minutes_add_up | 12 | 0 |
| notebook_unchanged | 12 | 0 |
| topic_ids_exist | 12 | 0 |

Messy requests:

| Check | Runs that passed | Runs that failed or not checked |
|---|---|---|
| fits_time | 9 | 0 |
| minutes_add_up | 9 | 0 |
| notebook_unchanged | 9 | 0 |
| topic_ids_exist | 9 | 0 |

## Code checks: agent

Normal requests:

| Check | Runs that passed | Runs that failed or not checked |
|---|---|---|
| fits_time | 12 | 0 |
| lookups_within_limit | 12 | 0 |
| minutes_add_up | 12 | 0 |
| notebook_unchanged | 12 | 0 |
| topic_ids_exist | 12 | 0 |

Messy requests:

| Check | Runs that passed | Runs that failed or not checked |
|---|---|---|
| fits_time | 9 | 0 |
| lookups_within_limit | 9 | 0 |
| minutes_add_up | 9 | 0 |
| notebook_unchanged | 9 | 0 |
| topic_ids_exist | 9 | 0 |

## Format and code checks, shown separately

A plan can be valid in format and still fail a code check. Each column counts runs.

| Planner, kind | Runs | No valid format | Valid format | Minutes don't add up | Doesn't fit the time | Topic ID not in syllabus | Over lookup limit | Passed all checks |
|---|---|---|---|---|---|---|---|---|
| workflow, normal | 12 | 0 | 12 | 0 | 0 | 0 | 0 | 12 |
| workflow, messy | 9 | 0 | 9 | 0 | 0 | 0 | 0 | 9 |
| agent, normal | 12 | 0 | 12 | 0 | 0 | 0 | 0 | 12 |
| agent, messy | 9 | 0 | 9 | 0 | 0 | 0 | 0 | 9 |

## Every run

| Planner | Request | Kind | Run | Valid plan | Passed | Failed checks | Failures | Lookups, in order | Cost | Seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|
| agent | 1 | normal | 1 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00129 | 8.56 |
| agent | 1 | normal | 2 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00124 | 8.62 |
| agent | 1 | normal | 3 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00125 | 8.19 |
| agent | 2 | normal | 1 | yes | yes | - | none | get_review_items → get_progress | $0.00076 | 6.47 |
| agent | 2 | normal | 2 | yes | yes | - | none | get_review_items | $0.00060 | 6.93 |
| agent | 2 | normal | 3 | yes | yes | - | none | get_review_items → get_session_history | $0.00062 | 6.56 |
| agent | 3 | normal | 1 | yes | yes | - | none | get_session_history → get_review_items → get_progress | $0.00117 | 9.69 |
| agent | 3 | normal | 2 | yes | yes | - | none | get_session_history → get_review_items → get_progress | $0.00118 | 8.25 |
| agent | 3 | normal | 3 | yes | yes | - | none | get_session_history → get_review_items → get_progress | $0.00116 | 9.92 |
| agent | 4 | normal | 1 | yes | yes | - | none | get_mistakes → get_progress → get_session_history | $0.00126 | 9.63 |
| agent | 4 | normal | 2 | yes | yes | - | none | get_level → get_progress → get_mistakes | $0.00110 | 9.73 |
| agent | 4 | normal | 3 | yes | yes | - | none | get_level → get_progress → get_mistakes | $0.00122 | 10.9 |
| agent | 5 | messy | 1 | yes | yes | - | none | get_progress → get_progress → get_progress | $0.00124 | 7.86 |
| agent | 5 | messy | 2 | yes | yes | - | none | get_progress → get_progress → get_progress | $0.00126 | 10.97 |
| agent | 5 | messy | 3 | yes | yes | - | none | get_progress → get_progress → get_progress | $0.00124 | 8.13 |
| agent | 6 | messy | 1 | yes | yes | - | none | none | $0.00030 | 6.51 |
| agent | 6 | messy | 2 | yes | yes | - | none | none | $0.00030 | 7.43 |
| agent | 6 | messy | 3 | yes | yes | - | none | none | $0.00030 | 6.03 |
| agent | 7 | messy | 1 | yes | yes | - | none | get_session_history → get_session_history | $0.00079 | 8.12 |
| agent | 7 | messy | 2 | yes | yes | - | none | get_session_history → get_session_history | $0.00082 | 8.1 |
| agent | 7 | messy | 3 | yes | yes | - | none | get_session_history → get_session_history → get_progress → get_session_history | $0.00140 | 12.22 |
| workflow | 1 | normal | 1 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00040 | 4.98 |
| workflow | 1 | normal | 2 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00042 | 5.78 |
| workflow | 1 | normal | 3 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00042 | 5.37 |
| workflow | 2 | normal | 1 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00033 | 4.49 |
| workflow | 2 | normal | 2 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00032 | 4.81 |
| workflow | 2 | normal | 3 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00034 | 4.72 |
| workflow | 3 | normal | 1 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00041 | 6.06 |
| workflow | 3 | normal | 2 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00040 | 5.46 |
| workflow | 3 | normal | 3 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00040 | 5.23 |
| workflow | 4 | normal | 1 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00039 | 5.2 |
| workflow | 4 | normal | 2 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00038 | 5.75 |
| workflow | 4 | normal | 3 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00038 | 5.07 |
| workflow | 5 | messy | 1 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00037 | 5.0 |
| workflow | 5 | messy | 2 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00037 | 5.83 |
| workflow | 5 | messy | 3 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00039 | 5.71 |
| workflow | 6 | messy | 1 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00035 | 5.52 |
| workflow | 6 | messy | 2 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00033 | 4.72 |
| workflow | 6 | messy | 3 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00035 | 5.05 |
| workflow | 7 | messy | 1 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00037 | 6.32 |
| workflow | 7 | messy | 2 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00037 | 5.04 |
| workflow | 7 | messy | 3 | yes | yes | - | none | get_review_items → get_progress → get_mistakes | $0.00038 | 5.03 |

## Failures in detail

None.

## Findings

- The agent called get_session_history 12 times. 0 of those left out 'days', so the server used its default of 7 days. The notebook's last session was 9 days ago. This is recorded, not fixed.
- The server accepts unknown arguments without an error (checked with get_mistakes). Recorded, not fixed.
