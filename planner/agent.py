"""Agent planner: the model gets the request and chooses lookups, then writes the plan.

Two phases:
1. Lookups. The model is offered the lookup tools and no response_format. It runs until it
   stops calling tools, or until it has made MAX_LOOKUPS lookups. Each tool call counts as one.
2. Final plan. One call with response_format (the plan schema) and no tools.
   If the reply is still not a valid plan, one retry with the error message.
"""

import json

from config import MAX_LOOKUPS, MAX_MODEL_TURNS
from model import Usage, chat
from plan import PLAN_RESPONSE_FORMAT, parse_plan
from prompt import AGENT_ROLE, OUTPUT_FORMAT, RULES
from tools import as_json_text, lookup_tools, run_lookup, server_session


def _parse_arguments(raw):
    if isinstance(raw, dict):
        return raw
    try:
        return json.loads(raw or "{}")
    except (json.JSONDecodeError, TypeError):
        return raw  # run_lookup will report it as wrong input


async def run_agent(request: str, data_dir, api_key: str) -> dict:
    usage = Usage()
    lookups = []
    refused = []
    format_errors = []
    plan = None
    text = ""

    async with server_session(data_dir) as session:
        tools = await lookup_tools(session)
        messages = [
            {"role": "system", "content": f"{AGENT_ROLE}\n\n{RULES}\n\n{OUTPUT_FORMAT}"},
            {"role": "user", "content": request},
        ]

        # Phase 1: lookups. No response_format here.
        for _ in range(MAX_MODEL_TURNS):
            if len(lookups) >= MAX_LOOKUPS:
                break
            response = chat(api_key, messages, tools)
            usage.add(response)
            message = response["choices"][0]["message"]
            calls = message.get("tool_calls") or []
            if not calls:
                break  # the model has stopped looking things up
            messages = messages + [{"role": "assistant", "content": message.get("content") or "", "tool_calls": calls}]
            for call in calls:
                name = call["function"]["name"]
                arguments = _parse_arguments(call["function"].get("arguments"))
                if len(lookups) >= MAX_LOOKUPS:
                    refused.append({"tool": name, "arguments": arguments})
                    content = f"Lookup limit of {MAX_LOOKUPS} reached. Write the plan now with what you have."
                else:
                    record = await run_lookup(session, name, arguments)
                    lookups.append(record)
                    content = as_json_text(record)
                messages = messages + [{"role": "tool", "tool_call_id": call["id"], "name": name, "content": content}]

    # Phase 2: the final plan. Drop a trailing text reply, so the schema call writes the plan itself.
    if messages[-1]["role"] == "assistant" and not messages[-1].get("tool_calls"):
        messages = messages[:-1]
    for _ in range(2):  # the plan, and at most one retry
        response = chat(api_key, messages, None, response_format=PLAN_RESPONSE_FORMAT)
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
        "refused_calls": refused,
        "model_turns": usage.calls,
        "plan": plan,
        "raw_reply": text,
        "format_errors": format_errors,
        "usage": usage.as_dict(),
    }
