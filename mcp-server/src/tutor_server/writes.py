"""The 6 tools that write something down. Each one checks its input first, then saves safely."""

import re
from datetime import timedelta

from . import storage
from .app import mcp
from .rules import (
    LEVEL_MAX_SCORE,
    LEVEL_PASS_SCORE,
    apply_correct_use,
    apply_mistake,
    apply_review_result,
    apply_taught,
    still_missing,
)
from .storage import SKILLS, TutorError, atomic_write_json, clean_text, data_dir, read_json
from .syllabus import load_syllabus

OTHER = "other"
_ITEM_ID = re.compile(r"^([mp])(\d{3,})$")


def _check_topic(topic_id: str, allow_other: bool) -> str:
    key = str(topic_id).strip()
    if allow_other and key == OTHER:
        return key
    if key not in load_syllabus().by_id:
        hint = " or 'other' if no topic fits" if allow_other else ""
        raise TutorError(
            f"Topic {key} doesn't exist. Use a syllabus ID such as A1-7.5{hint}. "
            "Call get_progress to see the valid topics."
        )
    return key


def _next_id(prefix: str, items: list) -> str:
    numbers = [int(item["id"][1:]) for item in items if str(item.get("id", "")).startswith(prefix)]
    return f"{prefix}{(max(numbers) if numbers else 0) + 1:03d}"


def _progress_path():
    return data_dir() / "progress.json"


def _mistakes_path():
    return data_dir() / "mistakes.json"


def _phrases_path():
    return data_dir() / "phrases.json"


@mcp.tool()
def log_mistake(phrase: str, correction: str, reason: str, topic_id: str) -> dict:
    """Save a real mistake I made, with its correction, the reason and the topic.

    Use: for a real mistake in my French.
    Don't use: for correct sentences, typos, or doubtful cases.
    topic_id is a syllabus ID such as A1-7.5, or 'other' if no topic fits.
    The same correction for the same topic adds to the count instead of making a second entry.
    Logging a mistake resets that topic's count to 0. A mastered topic goes back to learning.
    Returns: the saved mistake, how many times it has happened, and the topic's status.
    """
    phrase_text = clean_text(phrase, "phrase")
    correction_text = clean_text(correction, "correction")
    reason_text = clean_text(reason, "reason")
    topic = _check_topic(topic_id, allow_other=True)
    if phrase_text == correction_text:
        raise TutorError(
            "The phrase and the correction are the same, so there is no mistake to log. "
            "Log it only when the phrase needed changing."
        )

    day = storage.today()
    mistakes = read_json(_mistakes_path())
    existing = next(
        (m for m in mistakes if m["correction"] == correction_text and m["topic_id"] == topic),
        None,
    )
    tomorrow = (day + timedelta(days=1)).isoformat()
    if existing:
        existing["times"] += 1
        if day.isoformat() not in existing["dates"]:
            existing["dates"].append(day.isoformat())
        existing["next_review"] = tomorrow
        existing["review_step"] = 0
        saved = existing
        message = f"Mistake {saved['id']} seen again. It has happened {saved['times']} times. Review restarts tomorrow."
    else:
        saved = {
            "id": _next_id("m", mistakes),
            "topic_id": topic,
            "phrase": phrase_text,
            "correction": correction_text,
            "reason": reason_text,
            "times": 1,
            "dates": [day.isoformat()],
            "next_review": tomorrow,
            "review_step": 0,
        }
        mistakes.append(saved)
        message = f"Mistake {saved['id']} saved. First review: tomorrow."

    status = None
    if topic != OTHER:
        progress = read_json(_progress_path())
        entry = progress.get(topic)
        updated = apply_mistake(entry)
        if updated is not None and updated is not entry:
            progress[topic] = updated
            atomic_write_json(_progress_path(), progress)
        status = (updated or {"status": "not started"})["status"]

    atomic_write_json(_mistakes_path(), mistakes)
    return {
        "message": message,
        "id": saved["id"],
        "times": saved["times"],
        "topic_id": topic,
        "topic_status": status or "not tracked (other)",
    }


@mcp.tool()
def save_phrase(french: str, english: str, topic_id: str | None = None) -> dict:
    """Save a useful phrase I am learning, with its English meaning. It comes back for review tomorrow.

    Use: for a useful phrase I'm learning.
    Don't use: for every new word. Phrases are for chunks I want to remember.
    Refuses a phrase that is already saved.
    Returns: the saved phrase and its id.
    """
    french_text = clean_text(french, "french")
    english_text = clean_text(english, "english")
    topic = None
    if topic_id is not None:
        topic = _check_topic(topic_id, allow_other=True)

    phrases = read_json(_phrases_path())
    if any(p["french"].casefold() == french_text.casefold() for p in phrases):
        raise TutorError(f"'{french_text}' is already saved. Use get_review_items to see it when it is due.")

    day = storage.today()
    saved = {
        "id": _next_id("p", phrases),
        "french": french_text,
        "english": english_text,
        "topic_id": topic,
        "added": day.isoformat(),
        "next_review": (day + timedelta(days=1)).isoformat(),
        "review_step": 0,
    }
    phrases.append(saved)
    atomic_write_json(_phrases_path(), phrases)
    return {"message": f"Phrase {saved['id']} saved. First review: tomorrow.", "id": saved["id"]}


@mcp.tool()
def record_review(item_id: str, correct: bool) -> dict:
    """Record my answer to one review item: a saved phrase (p...) or a saved mistake (m...).

    Use: right after I answer a review item.
    Don't use: for a new mistake. Use log_mistake for that.
    Right: the next review is after 3, 7, 14, then 30 days. Wrong: the next review is tomorrow and the steps restart.
    A wrong answer on a saved mistake also resets its topic's count to 0.
    A right answer does not add to the topic's count, because a review question is a prompt.
    Returns: the next review date.
    """
    match = _ITEM_ID.match(str(item_id).strip().lower())
    if not match:
        raise TutorError(
            "item_id must look like m001 (a mistake) or p001 (a phrase). Get the id from get_review_items."
        )
    prefix = match.group(1)
    key = f"{prefix}{match.group(2)}"
    day = storage.today()

    if prefix == "p":
        phrases = read_json(_phrases_path())
        index = next((i for i, p in enumerate(phrases) if p["id"] == key), None)
        if index is None:
            raise TutorError(f"No phrase with id {key}. Get valid ids from get_review_items.")
        phrases[index] = apply_review_result(phrases[index], correct, day)
        atomic_write_json(_phrases_path(), phrases)
        return {"message": f"Phrase {key} recorded.", "next_review": phrases[index]["next_review"]}

    mistakes = read_json(_mistakes_path())
    index = next((i for i, m in enumerate(mistakes) if m["id"] == key), None)
    if index is None:
        raise TutorError(f"No mistake with id {key}. Get valid ids from get_review_items.")
    mistake = mistakes[index]
    mistakes[index] = apply_review_result(mistake, correct, day)
    topic_note = ""
    if not correct and mistake["topic_id"] != OTHER:
        progress = read_json(_progress_path())
        entry = progress.get(mistake["topic_id"])
        updated = apply_mistake(entry)
        if updated is not None and updated is not entry:
            progress[mistake["topic_id"]] = updated
            atomic_write_json(_progress_path(), progress)
            topic_note = f" Topic {mistake['topic_id']} count reset to 0."
    atomic_write_json(_mistakes_path(), mistakes)
    return {
        "message": f"Mistake {key} recorded.{topic_note}",
        "next_review": mistakes[index]["next_review"],
    }


@mcp.tool()
def update_topic(topic_id: str, event: str, evidence: str) -> dict:
    """Record that I was taught a topic, or that I used it correctly.

    event is 'taught' or 'correct_use'.
    Use: 'taught' right after explaining a topic. The topic moves to learning, with its count unchanged.
    Use: 'correct_use' when I used the topic correctly without help, or got it right in the level test.
    The evidence is what I said or did. It is required for correct_use.
    Don't use: if I was prompted, corrected or copied.
    You can't set 'mastered'. The server sets it when the rule is met: 4 correct uses in a row, on 2 different days.
    The same evidence can't be counted twice for one topic on one day.
    Returns: the new count and status, and what the topic still needs.
    """
    topic = _check_topic(topic_id, allow_other=False)
    event_name = str(event).strip().lower()
    if event_name not in ("taught", "correct_use"):
        raise TutorError("event must be 'taught' or 'correct_use'.")

    progress = read_json(_progress_path())
    entry = progress.get(topic)
    if event_name == "taught":
        updated = apply_taught(entry)
        message = "Topic marked as taught."
    else:
        evidence_text = clean_text(evidence, "evidence")
        updated = apply_correct_use(entry, storage.today(), evidence_text)
        message = "Correct use counted."
    progress[topic] = updated
    atomic_write_json(_progress_path(), progress)
    return {
        "message": message,
        "topic_id": topic,
        "status": updated["status"],
        "count": updated["count"],
        "still_missing": still_missing(updated),
    }


@mcp.tool()
def update_level(skill: str, cefr: str, score: int, evidence: str, confirmed: bool) -> dict:
    """Record the result of a complete level test for one skill (listening, reading, writing or speaking).

    Use: only after a complete level test of that skill.
    Don't use: after a good conversation. That is not a level test.
    cefr is the level tested (A1 or A2). score is out of 25.
    Refused without evidence, or unless confirmed is true. Claude must ask me first and only then send confirmed=true.
    15 or more: that becomes the skill's level. Below 15: saved as an attempt, and the level stays the same.
    Every result is kept in the history.
    Returns: whether it passed, and the level now recorded for the skill.
    """
    skill_name = str(skill).strip().lower()
    if skill_name not in SKILLS:
        raise TutorError(f"Skill must be one of {', '.join(SKILLS)}. Got '{skill}'.")
    level_code = str(cefr).strip().upper()
    if level_code not in load_syllabus().levels():
        raise TutorError(f"cefr must be one of {', '.join(load_syllabus().levels())}. Got '{cefr}'.")
    if isinstance(score, bool) or not isinstance(score, int) or not 0 <= score <= LEVEL_MAX_SCORE:
        raise TutorError(f"score must be a whole number from 0 to {LEVEL_MAX_SCORE}.")
    evidence_text = clean_text(evidence, "evidence")
    if confirmed is not True:
        raise TutorError(
            "Level not saved: confirmed must be true. Ask me first, and only send confirmed=true "
            "after I have agreed to record this result."
        )

    levels = read_json(data_dir() / "levels.json")
    entry = levels[skill_name]
    day = storage.today()
    passed = score >= LEVEL_PASS_SCORE
    entry["history"].append(
        {"date": day.isoformat(), "cefr": level_code, "score": score, "evidence": evidence_text, "passed": passed}
    )
    if passed:
        entry.update(cefr=level_code, score=score, tested=day.isoformat(), evidence=evidence_text)
        message = f"{skill_name.capitalize()} is now {level_code} ({score}/{LEVEL_MAX_SCORE})."
    else:
        message = (
            f"{score}/{LEVEL_MAX_SCORE} is below the pass mark of {LEVEL_PASS_SCORE}. "
            f"Saved as an attempt. {skill_name.capitalize()} stays at "
            f"{entry['cefr'] or 'not tested yet'}."
        )
    atomic_write_json(data_dir() / "levels.json", levels)
    return {
        "message": message,
        "passed": passed,
        "skill_level": entry["cefr"] or "not tested yet",
    }


@mcp.tool()
def save_session(duration_minutes: int, completed: list[str], skipped: list[str], notes: str = "") -> dict:
    """Save a summary of today's session. Call it once, when the session ends.

    Use: once, at the end of the session.
    Don't use: during the session, or to record one mistake. Use log_mistake for that.
    A second session on the same day is added to the list. It never replaces the first.
    Returns: the saved session and how many sessions are saved for today.
    """
    if isinstance(duration_minutes, bool) or not isinstance(duration_minutes, int) or not 1 <= duration_minutes <= 240:
        raise TutorError("duration_minutes must be a whole number from 1 to 240.")
    if not isinstance(completed, list) or not isinstance(skipped, list):
        raise TutorError("completed and skipped must be lists of text, for example [\"review\"]. Use [] if none.")
    done = [clean_text(item, "each completed item") for item in completed]
    missed = [clean_text(item, "each skipped item") for item in skipped]
    notes_text = clean_text(notes, "notes") if notes.strip() else ""

    day = storage.today()
    folder = data_dir() / "sessions"
    folder.mkdir(exist_ok=True)
    path = folder / f"{day.isoformat()}.json"
    sessions = read_json(path) if path.exists() else []
    if not isinstance(sessions, list):
        raise TutorError(f"{path.name} should hold a list of sessions. Nothing was changed. Fix the file, then try again.")
    entry = {"duration_minutes": duration_minutes, "completed": done, "skipped": missed, "notes": notes_text}
    sessions.append(entry)
    atomic_write_json(path, sessions)
    return {"message": f"Session saved. {len(sessions)} session(s) saved for {day.isoformat()}.", "session": entry}
