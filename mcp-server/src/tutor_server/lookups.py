"""The 5 tools that look something up. None of them change any data file."""

from datetime import date, timedelta

from . import storage
from .app import mcp
from .storage import SKILLS, TutorError, data_dir, read_json
from .syllabus import load_syllabus

SKILL_CODES = {"L": "listening", "R": "reading", "S": "speaking", "W": "writing"}
STATUSES = ("not started", "learning", "mastered")


def _check_level(level: str) -> str:
    syllabus = load_syllabus()
    code = str(level).strip().upper()
    if code not in syllabus.levels():
        raise TutorError(
            f"Level must be one of {', '.join(syllabus.levels())}. Got '{level}'. "
            "Use the level code, for example A1."
        )
    return code


def _units_in(level: str) -> int:
    return max(unit for (lvl, unit) in load_syllabus().unit_names if lvl == level)


def _progress_entry(progress: dict, topic_id: str) -> dict:
    return progress.get(topic_id, {"status": "not started", "count": 0})


def _parse_date(value: str) -> date:
    return date.fromisoformat(value)


@mcp.tool()
def get_level(skill: str | None = None) -> dict:
    """Get my current level per skill (listening, reading, writing, speaking), with score, date and evidence.

    Use: to set the difficulty of what you say or ask.
    Don't use: to choose a topic to teach. Use get_progress for that.
    Returns: each skill's level, score, date and evidence, or "not tested yet".
    """
    levels = read_json(data_dir() / "levels.json")
    if skill is not None:
        key = str(skill).strip().lower()
        if key not in SKILLS:
            raise TutorError(f"Skill must be one of {', '.join(SKILLS)}. Got '{skill}'.")
        names = [key]
    else:
        names = list(SKILLS)
    result = {}
    for name in names:
        entry = levels.get(name, {})
        if not entry.get("cefr"):
            result[name] = "not tested yet"
        else:
            result[name] = {
                "level": entry["cefr"],
                "score": entry.get("score"),
                "date": entry.get("tested"),
                "evidence": entry.get("evidence"),
            }
    return result


@mcp.tool()
def get_progress(level: str, unit: int | None = None) -> dict:
    """Get topic progress for a level (A1 or A2). Shows the next topic to teach.

    Use: to choose what to teach next. Also the list of topics in one unit, if unit is given.
    Don't use: to judge my level. Use get_level for that.
    Returns: for the level, % mastered and the next topic to teach (the first not-started topic in syllabus order).
    For each unit, how many topics are not started, learning and mastered.
    For each skill, the same three counts across the whole level, not per unit.
    With unit: the list of its topics, each with its status and count.
    """
    syllabus = load_syllabus()
    code = _check_level(level)
    progress = read_json(data_dir() / "progress.json")
    topics = [t for t in syllabus.topics if t.level == code]

    next_topic = None
    for topic in topics:
        if _progress_entry(progress, topic.id)["status"] == "not started":
            next_topic = {"id": topic.id, "unit": topic.unit, "name": topic.name}
            break
    next_text = (
        f"{next_topic['id']} {next_topic['name']}" if next_topic else "none: every topic has been started"
    )

    if unit is None:
        # Each topic is counted once in its unit, even if it trains several skills.
        units = {}
        for number in range(1, _units_in(code) + 1):
            unit_topics = [t for t in topics if t.unit == number]
            counts = {status: 0 for status in STATUSES}
            for topic in unit_topics:
                counts[_progress_entry(progress, topic.id)["status"]] += 1
            units[f"{code} Unit {number}"] = {
                "name": syllabus.unit_names[(code, number)],
                "topics": len(unit_topics),
                **counts,
            }
        # Per skill, counted across the whole level. A topic can train several skills,
        # so these numbers must not be added up across skills or across units.
        skills = {}
        for code_letter, skill_name in SKILL_CODES.items():
            counts = {status: 0 for status in STATUSES}
            for topic in topics:
                if code_letter in topic.skills:
                    counts[_progress_entry(progress, topic.id)["status"]] += 1
            total = sum(counts.values())
            counts["mastered_pct"] = round(100 * counts["mastered"] / total) if total else 0
            skills[skill_name] = counts
        mastered = sum(1 for t in topics if _progress_entry(progress, t.id)["status"] == "mastered")
        return {
            "level": code,
            "topics": len(topics),
            "mastered": mastered,
            "mastered_pct": round(100 * mastered / len(topics)),
            "next_topic": next_text,
            "units": units,
            "skills": skills,
        }

    if not isinstance(unit, int) or not 1 <= unit <= _units_in(code):
        raise TutorError(
            f"{code} has units 1 to {_units_in(code)}. Call get_progress with a valid unit, "
            f"or without one to see all units."
        )
    rows = []
    for topic in topics:
        if topic.unit != unit:
            continue
        entry = _progress_entry(progress, topic.id)
        rows.append(
            {
                "id": topic.id,
                "name": topic.name,
                "status": entry["status"],
                "count": entry.get("count", 0),
            }
        )
    return {
        "level": code,
        "unit": unit,
        "name": syllabus.unit_names[(code, unit)],
        "topics": rows,
        "next_topic": next_text,
    }


@mcp.tool()
def get_review_items(count: int = 10) -> dict:
    """Get the saved phrases and mistakes that are due for review today or earlier, oldest first.

    Use: at the start of a session, to build the review.
    Don't use: to find patterns in my mistakes. Use get_mistakes for that.
    Returns: up to `count` items (1 to 20), each with its id, type and the text to review.
    """
    if not isinstance(count, int) or not 1 <= count <= 20:
        raise TutorError("count must be a whole number from 1 to 20.")
    folder = data_dir()
    now = storage.today()
    due = []
    for mistake in read_json(folder / "mistakes.json"):
        if _parse_date(mistake["next_review"]) <= now:
            due.append((mistake["next_review"], 0, {
                "id": mistake["id"],
                "type": "mistake",
                "phrase": mistake["phrase"],
                "correction": mistake["correction"],
                "reason": mistake["reason"],
                "topic_id": mistake["topic_id"],
                "due": mistake["next_review"],
            }))
    for phrase in read_json(folder / "phrases.json"):
        if _parse_date(phrase["next_review"]) <= now:
            due.append((phrase["next_review"], 1, {
                "id": phrase["id"],
                "type": "phrase",
                "french": phrase["french"],
                "english": phrase["english"],
                "due": phrase["next_review"],
            }))
    due.sort(key=lambda row: (row[0], row[1]))
    items = [row[2] for row in due[:count]]
    return {"due_today_or_earlier": len(due), "items": items}


@mcp.tool()
def get_mistakes(topic_id: str | None = None, days: int | None = None, limit: int = 20) -> dict:
    """Find the mistakes I keep making, most frequent first. Can filter by topic and by recent days.

    Use: to find what keeps going wrong, for example for a topic or this week.
    Don't use: for the daily review. Use get_review_items for that.
    Returns: matching mistakes with the correction, reason, topic and how many times they happened.
    """
    if not isinstance(limit, int) or not 1 <= limit <= 100:
        raise TutorError("limit must be a whole number from 1 to 100.")
    if days is not None and (not isinstance(days, int) or days < 1):
        raise TutorError("days must be a whole number of 1 or more, or left out to search all time.")
    if topic_id is not None:
        topic_key = str(topic_id).strip()
        if topic_key != "other" and topic_key not in load_syllabus().by_id:
            raise TutorError(
                f"Topic {topic_key} doesn't exist. Call get_progress to see valid topic IDs, "
                "or use 'other'."
            )
    now = storage.today()
    cutoff = now - timedelta(days=days) if days is not None else None
    matches = []
    for mistake in read_json(data_dir() / "mistakes.json"):
        if topic_id is not None and mistake["topic_id"] != topic_key:
            continue
        dates = [_parse_date(d) for d in mistake.get("dates", [])]
        if cutoff is not None and not any(d > cutoff for d in dates):
            continue
        matches.append((mistake["times"], max(dates) if dates else None, mistake))
    matches.sort(key=lambda row: (-row[0], -(row[1].toordinal() if row[1] else 0)))
    return {
        "found": len(matches),
        "mistakes": [
            {
                "id": m["id"],
                "topic_id": m["topic_id"],
                "phrase": m["phrase"],
                "correction": m["correction"],
                "reason": m["reason"],
                "times": m["times"],
                "last_seen": last.isoformat() if last else None,
            }
            for _, last, m in matches[:limit]
        ],
    }


@mcp.tool()
def get_session_history(days: int = 7) -> dict:
    """Get short summaries of the last sessions, newest first. Covers today and the days before, up to 30 days back.

    Use: to pick up where we stopped last time.
    Don't use: to find one specific mistake. Use get_mistakes for that.
    Returns: for each session: date, duration, what was completed, what was skipped and notes.
    """
    if not isinstance(days, int) or not 1 <= days <= 30:
        raise TutorError("days must be a whole number from 1 to 30.")
    folder = data_dir() / "sessions"
    now = storage.today()
    cutoff = now - timedelta(days=days - 1)
    found = []
    if folder.is_dir():
        for path in folder.glob("*.json"):
            try:
                day = date.fromisoformat(path.stem)
            except ValueError:
                continue  # not a dated session file
            if cutoff <= day <= now:
                for entry in read_json(path):
                    found.append((day, entry))
    found.sort(key=lambda row: row[0], reverse=True)
    return {
        "sessions": [
            {
                "date": day.isoformat(),
                "duration_minutes": entry.get("duration_minutes"),
                "completed": entry.get("completed", []),
                "skipped": entry.get("skipped", []),
                "notes": entry.get("notes", ""),
            }
            for day, entry in found
        ]
    }
