"""Step 3: the 6 tools that write something down, including the mastery rule."""

from datetime import date

import pytest

from tutor_server import storage
from tutor_server.lookups import get_progress
from tutor_server.storage import TutorError, read_json
from tutor_server.writes import (
    log_mistake,
    record_review,
    save_phrase,
    save_session,
    update_level,
    update_topic,
)


def set_day(monkeypatch, day: date) -> None:
    monkeypatch.setattr(storage, "today", lambda: day)


def entry(learner, topic_id):
    return read_json(learner / "progress.json").get(topic_id)


# ---- Step 3a: mastery rule ----------------------------------------------------

# Test 2: 4 correct uses on one day: still learning
def test_02_four_uses_on_one_day_stays_learning(learner, monkeypatch):
    set_day(monkeypatch, date(2026, 12, 23))
    for i in range(4):
        update_topic("A1-2.1", "correct_use", f"phrase {i}")
    result = entry(learner, "A1-2.1")
    assert result["status"] == "learning"
    assert result["count"] == 4
    assert result["mastered_on"] is None


# Test 3: 4 correct uses over 2 days: mastered
def test_03_four_uses_over_two_days_is_mastered(learner, monkeypatch):
    set_day(monkeypatch, date(2026, 12, 21))
    update_topic("A1-2.1", "correct_use", "one")
    update_topic("A1-2.1", "correct_use", "two")
    set_day(monkeypatch, date(2026, 12, 22))
    update_topic("A1-2.1", "correct_use", "three")
    result = update_topic("A1-2.1", "correct_use", "four")
    assert result["status"] == "mastered"
    assert result["still_missing"] == []
    stored = entry(learner, "A1-2.1")
    assert stored["status"] == "mastered"
    assert stored["mastered_on"] == "2026-12-22"


def test_mastered_is_never_set_by_taught(learner, monkeypatch):
    set_day(monkeypatch, date(2026, 12, 23))
    result = update_topic("A1-3.1", "taught", "explained the time")
    assert result["status"] == "learning"
    assert result["count"] == 0


# Test 4: 3 correct, 1 mistake, 1 correct: the count is 1
def test_04_mistake_resets_the_streak(learner, monkeypatch):
    set_day(monkeypatch, date(2026, 12, 23))
    for i in range(3):
        update_topic("A1-2.1", "correct_use", f"good {i}")
    log_mistake("Je suis chat", "J'ai un chat", "avoir not être", "A1-2.1")
    result = update_topic("A1-2.1", "correct_use", "good 3")
    assert result["count"] == 1
    assert entry(learner, "A1-2.1")["count"] == 1


# Test 5: a mistake on a mastered topic: learning, count 0
def test_05_mistake_on_mastered_topic_goes_back_to_learning(learner, monkeypatch):
    set_day(monkeypatch, date(2026, 12, 23))
    assert entry(learner, "A1-1.4")["status"] == "mastered"  # from the fake learner
    log_mistake("Je suis chien", "J'ai un chien", "avoir not être", "A1-1.4")
    stored = entry(learner, "A1-1.4")
    assert stored["status"] == "learning"
    assert stored["count"] == 0
    assert stored["mastered_on"] is None


# Test 6: taught on a new topic: learning, count 0; get_progress moves to the next topic
def test_06_taught_new_topic_then_next_topic_moves_on(learner, monkeypatch):
    set_day(monkeypatch, date(2026, 12, 23))
    before = get_progress("A1")["next_topic"]
    assert before.startswith("A1-1.3 ")
    result = update_topic("A1-1.3", "taught", "explained spelling")
    assert result["status"] == "learning"
    assert result["count"] == 0
    assert get_progress("A1")["next_topic"].startswith("A1-1.5 ")


# Test 7: a mistake on a not-started topic: still not started, still offered to teach
def test_07_mistake_on_not_started_topic_stays_not_started(learner, monkeypatch):
    set_day(monkeypatch, date(2026, 12, 23))
    log_mistake("Je suis dix ans", "J'ai dix ans", "avoir for age", "A1-5.1")
    assert entry(learner, "A1-5.1") is None  # no progress entry was created
    unit5 = get_progress("A1", unit=5)
    topic = next(t for t in unit5["topics"] if t["id"] == "A1-5.1")
    assert topic["status"] == "not started"
    assert get_progress("A1")["next_topic"].startswith("A1-1.3 ")


# ---- Step 3b: saving ----------------------------------------------------------

# Test 8: the same mistake twice: one entry, times is 2
def test_08_same_mistake_twice_is_one_entry(learner, monkeypatch):
    set_day(monkeypatch, date(2026, 12, 23))
    before = len(read_json(learner / "mistakes.json"))
    log_mistake("J'ai allé", "Je suis allé", "aller uses être", "A1-7.5")
    log_mistake("Je suis allé hier", "Je suis allé", "aller uses être", "A1-7.5")
    mistakes = read_json(learner / "mistakes.json")
    assert len(mistakes) == before + 1
    saved = next(m for m in mistakes if m["correction"] == "Je suis allé" and m["topic_id"] == "A1-7.5")
    assert saved["times"] == 2
    assert saved["next_review"] == "2026-12-24"


# Test 9: phrase same as correction: refused
def test_09_phrase_same_as_correction_is_refused(learner, monkeypatch):
    set_day(monkeypatch, date(2026, 12, 23))
    with pytest.raises(TutorError) as info:
        log_mistake("Je suis allé", "Je suis allé", "none", "A1-7.5")
    assert "same" in str(info.value)


# Test 10: two sessions in one day: both kept
def test_10_two_sessions_same_day_are_both_kept(learner, monkeypatch):
    set_day(monkeypatch, date(2026, 12, 23))
    save_session(20, ["review"], ["conversation"], "first half")
    save_session(15, ["A1-2.1"], [], "")
    sessions = read_json(learner / "sessions" / "2026-12-23.json")
    assert len(sessions) == 2
    assert sessions[0]["notes"] == "first half"
    assert sessions[1]["duration_minutes"] == 15


# ---- Step 3c: limits ----------------------------------------------------------

# Test 13: update_level without evidence or confirmation: refused
def test_13_update_level_without_evidence_or_confirmation_is_refused(learner):
    with pytest.raises(TutorError) as info:
        update_level("writing", "A1", 18, "   ", True)
    assert "evidence is empty" in str(info.value)
    with pytest.raises(TutorError) as info:
        update_level("writing", "A1", 18, "Wrote a 60-word email", False)
    assert "Ask me first" in str(info.value)
    levels = read_json(learner / "levels.json")
    assert levels["writing"]["cefr"] is None
    assert levels["writing"]["history"] == []


# Test 14: a score of 14/25: saved as an attempt, level unchanged
def test_14_score_below_15_is_an_attempt_and_level_is_unchanged(learner, monkeypatch):
    set_day(monkeypatch, date(2026, 12, 23))
    result = update_level("reading", "A2", 14, "Level test, reading", True)
    assert result["passed"] is False
    assert result["skill_level"] == "A1"  # reading was already A1 in the fake learner
    stored = read_json(learner / "levels.json")["reading"]
    assert stored["cefr"] == "A1"
    assert stored["score"] == 16
    assert stored["history"][-1]["score"] == 14
    assert stored["history"][-1]["passed"] is False
    assert len(stored["history"]) == 2


def test_update_level_pass_sets_the_level(learner, monkeypatch):
    set_day(monkeypatch, date(2026, 12, 23))
    result = update_level("writing", "A1", 15, "Level test, writing", True)
    assert result["passed"] is True
    assert result["skill_level"] == "A1"
    assert read_json(learner / "levels.json")["writing"]["tested"] == "2026-12-23"


# Test 15: an unknown topic: an error that says what to do
def test_15_unknown_topic_says_what_to_do(learner):
    with pytest.raises(TutorError) as info:
        update_topic("A1-9.2", "taught", "x")
    message = str(info.value)
    assert "Topic A1-9.2 doesn't exist" in message
    assert "get_progress" in message


def test_same_evidence_twice_on_one_day_is_refused(learner, monkeypatch):
    set_day(monkeypatch, date(2026, 12, 23))
    update_topic("A1-2.1", "correct_use", "J'habite à Paris")
    with pytest.raises(TutorError) as info:
        update_topic("A1-2.1", "correct_use", "J'habite à Paris")
    assert "already counted" in str(info.value)


def test_correct_use_requires_evidence(learner):
    with pytest.raises(TutorError):
        update_topic("A1-2.1", "correct_use", "")


def test_bad_event_is_refused(learner):
    with pytest.raises(TutorError) as info:
        update_topic("A1-2.1", "mastered", "x")
    assert "'taught' or 'correct_use'" in str(info.value)


# ---- Phrases and review (checks on the tools in this step) -------------------

def test_save_phrase_and_refuse_duplicate(learner, monkeypatch):
    set_day(monkeypatch, date(2026, 12, 23))
    result = save_phrase("Bon appétit", "Enjoy your meal")
    assert result["id"] == "p002"
    saved = read_json(learner / "phrases.json")[-1]
    assert saved["next_review"] == "2026-12-24"
    with pytest.raises(TutorError) as info:
        save_phrase("bon APPÉTIT", "Enjoy your meal")
    assert "already saved" in str(info.value)


def test_review_right_answers_follow_3_7_14_30_days(learner, monkeypatch):
    dates = []
    start = date(2026, 12, 23)
    for offset in range(5):
        set_day(monkeypatch, start)
        result = record_review("m001", True)
        dates.append(result["next_review"])
        start = date.fromisoformat(result["next_review"])
    assert dates == ["2026-12-26", "2027-01-02", "2027-01-16", "2027-02-15", "2027-03-17"]


def test_review_wrong_answer_restarts_steps(learner, monkeypatch):
    set_day(monkeypatch, date(2026, 12, 23))
    record_review("m001", True)   # step 0 -> 3 days, step now 1
    set_day(monkeypatch, date(2026, 12, 26))
    result = record_review("m001", False)
    assert result["next_review"] == "2026-12-27"
    stored = read_json(learner / "mistakes.json")[0]
    assert stored["review_step"] == 0
    # A1-7.5 is not started in the fake learner, so no progress entry is created
    assert entry(learner, "A1-7.5") is None


def test_review_wrong_on_mastered_mistake_topic_goes_back_to_learning(learner, monkeypatch):
    set_day(monkeypatch, date(2026, 12, 23))
    # m002 belongs to A1-1.4, which is mastered in the fake learner
    record_review("m002", False)
    stored = entry(learner, "A1-1.4")
    assert stored["status"] == "learning"
    assert stored["count"] == 0


def test_record_review_rejects_bad_or_unknown_ids(learner):
    with pytest.raises(TutorError) as info:
        record_review("mistake-one", True)
    assert "m001" in str(info.value)
    with pytest.raises(TutorError) as info:
        record_review("m999", True)
    assert "No mistake with id m999" in str(info.value)
