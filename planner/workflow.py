"""Workflow planner: code runs the three lookups, then one model call writes the plan."""

import json

from model import Usage, chat
from plan import PLAN_RESPONSE_FORMAT, parse_plan
from prompt import OUTPUT_FORMAT, RULES, WORKFLOW_ROLE
from tools import as_json_text, run_lookup, server_session

WORKFLOW_LOOKUPS = [
    ("get_review_items", {"count": 10}),
    ("get_progress", {"level": "A1"}),
    ("get_mistakes", {"limit": 20}),
]


async def run_workflow(request: str, data_dir, api_key: str) -> dict:
    usage = Usage()
    lookups = []
    notebook = {}
    async with server_session(data_dir) as session:
        for name, arguments in WORKFLOW_LOOKUPS:
            record = await run_lookup(session, name, arguments)
            lookups.append(record)
            notebook[name] = as_json_text(record)

    messages = [
        {"role": "system", "content": f"{WORKFLOW_ROLE}\n\n{RULES}\n\n{OUTPUT_FORMAT}"},
        {
            "role": "user",
            "content": f"My request: {request}\n\nMy notebook:\n{json.dumps(notebook, ensure_ascii=False, indent=1)}",
        },
    ]

    format_errors = []
    plan = None
    text = ""
    for attempt in range(2):  # one retry if the format is wrong
        response = chat(api_key, messages, response_format=PLAN_RESPONSE_FORMAT)
        usage.add(response)
        text = response["choices"][0]["message"].get("content") or ""
        plan, error = parse_plan(text)
        if plan is not None:
            break
        format_errors.append(error)
        messages = messages + [
            {"role": "assistant", "content": text},
            {"role": "user", "content": f"That reply was not in the required format: {error}. Reply again with only the JSON object."},
        ]

    return {
        "lookups": lookups,
        "refused_calls": [],
        "model_turns": usage.calls,
        "plan": plan,
        "raw_reply": text,
        "format_errors": format_errors,
        "usage": usage.as_dict(),
    }
