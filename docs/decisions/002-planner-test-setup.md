# 002: Planner test setup

Decided 24 Dec 2026, before the first test run.

**Question:** Which is better for planning a session: a fixed workflow (code does the lookups, one model call writes the plan) or an agent (the model chooses the lookups)?

**Options:** workflow planner, agent planner. Both get the same model, the same rules and the same notebook.

## Choices
1. **Read only.** Planners may use only `get_level`, `get_progress`, `get_review_items`, `get_mistakes` and `get_session_history`. Enforced in code (`planner/tools.py`).
2. **Same model for both planners.** `ministral-3b-2512`, set in `planner/config.py`. Chosen because Mistral's model page lists it as GA with Function Calling and a dated name. The "latest" alias is not used, so results don't shift when it moves. Mistral's own function-calling page could not be read during the check, so that part rests on the model page.
3. **Agent limit: 5 lookups.** Each tool call counts as one, even if several come in one reply. At the limit the tools are removed from the request, and the model must write the plan.
4. **Real MCP server.** `mcp-server/` is used unchanged, through an MCP client over stdio with `FRENCH_TUTOR_DATA` pointing at a temporary copy of the fake learner.
5. **Workflow lookups:** `get_review_items` (count 10), `get_progress` (level A1), `get_mistakes` (limit 20). Fixed in code.
6. **Temperature 0**, so repeated runs of the same prompt are as comparable as the model allows.
7. **Key:** read from `.env` under the name `MISTRAL_API_KEY`. Never printed or saved.

## The 7 test requests
Typos are kept. These are used only by the test runner, never in a prompt.

Normal:
1. Let's start today's session
2. I have only 10 mins today
3. I missed the entirety of last week
4. I didn't understaand how to write etre conjugation

Messy:
5. I want to skip to passe compose
6. why is du used to signify less?
7. I have class tomorrow on something I missed, but I don't remember what

## Why
We want to know whether a fixed workflow plans as well as an agent that chooses its own lookups, on the same model. Keeping the model, rules and data the same means any difference comes from the design.

## Open
- A 3B model may choose tools poorly. A weak agent result could reflect the model, not the design. Mistral Small 4 is the planned check, not run yet.
