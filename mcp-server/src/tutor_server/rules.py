"""The rules the server applies, as plain code. No AI, no file reading or writing here.

Decisions (see SPEC.md sections 3 and 4):
- Mastered = 4 or more correct uses in a row AND on at least 2 different days.
  "In a row" is enforced by clearing the uses list on any mistake, so the list is the current streak.
- Review gaps after right answers: 3, 7, 14, then 30 days. A wrong answer means tomorrow and the steps restart.
- A repeated mistake (same correction and topic) also restarts its review at tomorrow. The spec does not
  say this, so it is our choice: it matches "a repeated mistake returns as practice until I use it correctly".
"""

from datetime import date, timedelta

from .storage import TutorError

MASTERY_USES = 4
MASTERY_DAYS = 2
REVIEW_GAPS_DAYS = (3, 7, 14, 30)
LEVEL_PASS_SCORE = 15
LEVEL_MAX_SCORE = 25


def new_entry() -> dict:
    return {"status": "not started", "count": 0, "uses": [], "mastered_on": None}


def is_started(entry: dict | None) -> bool:
    return entry is not None and entry.get("status", "not started") != "not started"


def is_mastered(uses: list) -> bool:
    days = {use["date"] for use in uses}
    return len(uses) >= MASTERY_USES and len(days) >= MASTERY_DAYS


def apply_taught(entry: dict | None) -> dict:
    """I was taught the topic. A not-started topic moves to learning. Anything else is left as it is."""
    entry = dict(entry) if entry else new_entry()
    if entry["status"] == "not started":
        entry.update(status="learning", count=0, uses=[], mastered_on=None)
    return entry


def apply_correct_use(entry: dict | None, day: date, evidence: str) -> dict:
    """Count one correct use without help. Marks the topic mastered when the rule is met."""
    entry = dict(entry) if entry else new_entry()
    uses = list(entry.get("uses", []))
    day_text = day.isoformat()
    if any(use["date"] == day_text and use["evidence"] == evidence for use in uses):
        raise TutorError(
            "That same evidence is already counted for this topic today. "
            "Count a different use, or try again tomorrow."
        )
    if entry["status"] == "not started":
        entry["status"] = "learning"
    uses.append({"date": day_text, "evidence": evidence})
    entry["uses"] = uses
    entry["count"] = len(uses)
    if entry["status"] != "mastered" and is_mastered(uses):
        entry["status"] = "mastered"
        entry["mastered_on"] = day_text
    return entry


def apply_mistake(entry: dict | None) -> dict | None:
    """A mistake on this topic. Count goes to 0. Mastered goes back to learning.
    A not-started topic has no entry, so it stays not started and is still offered to teach."""
    if not is_started(entry):
        return entry
    entry = dict(entry)
    entry.update(status="learning", count=0, uses=[], mastered_on=None)
    return entry


def still_missing(entry: dict) -> list:
    """Plain words for what the topic still needs before it is mastered."""
    if entry["status"] == "mastered":
        return []
    uses = entry.get("uses", [])
    missing = []
    if len(uses) < MASTERY_USES:
        missing.append(f"{MASTERY_USES - len(uses)} more correct use(s)")
    days = len({use["date"] for use in uses})
    if days < MASTERY_DAYS:
        missing.append(f"uses on {MASTERY_DAYS - days} more different day(s)")
    return missing


def review_gap(step: int) -> int:
    return REVIEW_GAPS_DAYS[min(step, len(REVIEW_GAPS_DAYS) - 1)]


def apply_review_result(item: dict, correct: bool, day: date) -> dict:
    """Update a saved phrase or mistake after I answered it in review."""
    item = dict(item)
    step = item.get("review_step", 0)
    if correct:
        item["next_review"] = (day + timedelta(days=review_gap(step))).isoformat()
        item["review_step"] = min(step + 1, len(REVIEW_GAPS_DAYS))
    else:
        item["next_review"] = (day + timedelta(days=1)).isoformat()
        item["review_step"] = 0
    return item
