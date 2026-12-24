"""Reads and checks a plan. Used by both planners and by run.py."""

import json
import re

from config import DEFAULT_MINUTES, SYLLABUS_FILE


def syllabus_ids() -> set:
    """Topic IDs from the syllabus table rows (read only)."""
    ids = set()
    for line in SYLLABUS_FILE.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^\| (A[12]-\d+\.\d+) \|", line)
        if match:
            ids.add(match.group(1))
    return ids


def parse_plan(text: str):
    """Returns (plan, None) if the text is a valid plan, or (None, reason) if not."""
    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", (text or "").strip())
    try:
        plan = json.loads(cleaned)
    except json.JSONDecodeError as error:
        return None, f"not valid JSON ({error.msg})"
    if not isinstance(plan, dict):
        return None, "the reply is not a JSON object"
    activities = plan.get("activities")
    if not isinstance(activities, list) or not activities:
        return None, "'activities' must be a non-empty list"
    for i, item in enumerate(activities):
        if not isinstance(item, dict):
            return None, f"activity {i + 1} is not an object"
        if not isinstance(item.get("minutes"), int):
            return None, f"activity {i + 1} needs 'minutes' as a whole number"
        if not isinstance(item.get("activity"), str):
            return None, f"activity {i + 1} needs 'activity' as text"
        if item.get("topic_id") is not None and not isinstance(item.get("topic_id"), str):
            return None, f"activity {i + 1} has a 'topic_id' that is not text or null"
        if not isinstance(item.get("reason"), str):
            return None, f"activity {i + 1} needs 'reason' as text"
    if not isinstance(plan.get("total_minutes"), int):
        return None, "'total_minutes' must be a whole number"
    question = plan.get("question")
    if question is not None and not isinstance(question, str):
        return None, "'question' must be text or null"
    return plan, None


def check_plan(plan, minutes_available, valid_ids: set) -> dict:
    """Code checks on a valid plan. Returns True/False per check."""
    if minutes_available is None:
        minutes_available = DEFAULT_MINUTES
    total = plan["total_minutes"]
    return {
        "minutes_add_up": sum(a["minutes"] for a in plan["activities"]) == total,
        "fits_time": total <= minutes_available,
        "topic_ids_exist": all(
            a["topic_id"] is None or a["topic_id"] in valid_ids for a in plan["activities"]
        ),
    }


# The format every plan must follow. Sent with every model call, in both planners.
# topic_id is one syllabus ID, or null when there is none (the prompt says "null").
PLAN_RESPONSE_FORMAT = {
    "type": "json_schema",
    "json_schema": {
        "name": "session_plan",
        "strict": True,
        "schema": {
            "type": "object",
            "additionalProperties": False,
            "required": ["activities", "total_minutes", "question"],
            "properties": {
                "activities": {
                    "type": "array",
                    "minItems": 1,
                    "items": {
                        "type": "object",
                        "additionalProperties": False,
                        "required": ["minutes", "activity", "topic_id", "reason"],
                        "properties": {
                            "minutes": {"type": "integer"},
                            "activity": {"type": "string"},
                            "topic_id": {
                                "anyOf": [
                                    {"type": "string", "pattern": r"^A[12]-[0-9]+\.[0-9]+$"},
                                    {"type": "null"},
                                ]
                            },
                            "reason": {"type": "string"},
                        },
                    },
                },
                "total_minutes": {"type": "integer"},
                "question": {"anyOf": [{"type": "string"}, {"type": "null"}]},
            },
        },
    },
}
