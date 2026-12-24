# 003: Session planner

Decided 24 Dec 2026, at the end of Part 2.

**Question:** How should the tutor plan a session: a fixed workflow (code runs three lookups, then one model call writes the plan), or an agent (the model chooses its own lookups, up to 5)?

**Decision:** Use the **workflow**, with **Mistral Small 4** (`mistral-small-2603`, the dated alias on Mistral's model page).

## Results

Same prompts, same tools, same limits and same code checks for every row. The score is the sum of the two scored plans per planner (0, 1 or 2 each, 7 requests, so the maximum is 14 per planner). Scores come from one scored run per request.

| Model | Planner | Score (normal / messy / total) | Runs passed all checks | Avg lookups per run | Total cost | Avg seconds per run |
|---|---|---|---|---|---|---|
| Ministral 3B | workflow | 7 / 2 / 9 | 15 of 21 | 3.00 | $0.00393 | 5.15 |
| Ministral 3B | agent | 4 / 1 / 5 | 7 of 21 | 1.19 | $0.00744 | 6.31 |
| Small 4 | workflow | 8 / 4 / 12 | 21 of 21 | 3.00 | $0.00788 | 5.29 |
| Small 4 | agent | 4 / 4 / 8 | 21 of 21 | 2.33 | $0.02050 | 8.52 |

Ministral 3B results are from the first set of runs, with the agent after the response-format fix. Small 4 results are from its own set of 42 runs.

## Why
- On Small 4, the workflow scored higher than the agent, and passed every code check in every run.
- The workflow always runs the same three lookups, so its results are easier to repeat and to explain.
- It costs less and is quicker per run than the agent on the same model.
- The Ministral 3B agent often made no lookups at all and missed checks, so the small model is not enough for the agent design.

## Limits
- **One scored run per request.** Each request has one scored plan per planner (run 1 only). The other two runs were checked by code but not scored by a person. Scores cannot show how much a planner varies from run to run.
- **One fake learner.** All requests were tested against one invented notebook, built by `planner/make_notebook.py`. A real notebook may behave differently.
- **Scorer.** The scores were supplied in a message, and the scorer is not recorded. Claude Code did not score them.
- **Code checks look only at structured fields.** Topic IDs written inside plan text are not checked. One Ministral plan named a topic that is not in the syllabus, and no check caught it.
- **The history tool looks back only 7 days by default.** The agent did not ask for longer in some runs, and missed a session 9 days old. This is a known weakness of the agent, and is in the Part 3 list below.

## Part 3: changes to make (not built yet)
1. Add `get_session_history` (30 days) as a fourth fixed check in the workflow.
2. Calculate total minutes in code, rather than trusting the model's total.
3. Make the history tool say when the last session was.

These come from the Part 2 results: the 7-day default, and totals that did not match their activities.
