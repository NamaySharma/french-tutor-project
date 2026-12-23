"""Step 2: the 5 tools that look something up. None of them may change a data file."""

import pytest

from tutor_server import lookups
from tutor_server.storage import TutorError

EXPECTED_DESCRIPTIONS = {
    "get_level", "get_progress", "get_review_items", "get_mistakes", "get_session_history",
}


def _snapshot(folder):
    return {p.relative_to(folder): p.read_bytes() for p in folder.rglob("*") if p.is_file()}


def test_each_lookup_tool_has_use_and_dont_use_lines_in_its_description():
    for name in EXPECTED_DESCRIPTIONS:
        text = getattr(lookups, name).__doc__ or ""
        assert "Use:" in text, name
        assert "Don't use:" in text, name


def test_get_level_shows_untested_and_tested_skills(learner):
    result = lookups.get_level()
    assert result["listening"] == "not tested yet"
    assert result["reading"]["level"] == "A1"
    assert result["reading"]["score"] == 16
    assert result["reading"]["date"] == "2026-12-15"


def test_get_level_one_skill_and_bad_skill(learner):
    assert lookups.get_level("reading")["reading"]["level"] == "A1"
    with pytest.raises(TutorError) as info:
        lookups.get_level("grammar")
    assert "Skill must be one of listening, reading, writing, speaking" in str(info.value)


def test_get_progress_summary_and_next_topic(learner):
    result = lookups.get_progress("A1")
    assert result["topics"] == 51
    assert result["mastered"] == 1            # A1-1.4 in sample data
    assert result["mastered_pct"] == 2
    # A1-1.1 and A1-1.2 are learning, A1-1.3 is the first not started in order
    assert result["next_topic"] == "A1-1.3 Spell my name, give my phone number and email"
    assert len(result["units"]) == 7
    unit1 = result["units"]["A1 Unit 1"]
    assert unit1["name"] == "First contact"
    # Unit 1: A1-1.1 and A1-1.2 are learning, A1-1.4 is mastered
    assert unit1["learning"] == 2
    assert unit1["mastered"] == 1
    # Per skill, across the whole level: only A1-1.1 is learning and has listening (A1-1.2 is S W)
    assert result["skills"]["listening"]["learning"] == 1


def test_get_progress_one_unit_lists_its_topics(learner):
    result = lookups.get_progress("a1", unit=1)
    assert result["level"] == "A1"
    assert len(result["topics"]) == 7
    first = result["topics"][0]
    assert first == {"id": "A1-1.1", "name": "Greet and say goodbye, choosing *tu* or *vous*",
                     "status": "learning", "count": 2}


# Test 17: the three counts of each unit add up to its number of topics,
# and a topic that trains several skills is counted once in its unit
def test_17_unit_counts_add_up_to_its_topics_and_multi_skill_topics_count_once(learner):
    from tutor_server.syllabus import load_syllabus

    syllabus = load_syllabus()
    result = lookups.get_progress("A1")
    for number in range(1, 8):
        name = f"A1 Unit {number}"
        unit = result["units"][name]
        real_topics = [t for t in syllabus.topics if t.level == "A1" and t.unit == number]
        assert unit["topics"] == len(real_topics), name
        total = unit["not started"] + unit["learning"] + unit["mastered"]
        assert total == len(real_topics), name
    # A1-1.1 trains listening and speaking, but is one topic: unit 1 has 7 topics, not 14
    assert result["units"]["A1 Unit 1"]["topics"] == 7


def test_get_progress_bad_level_and_bad_unit_say_what_to_do(learner):
    with pytest.raises(TutorError) as info:
        lookups.get_progress("B2")
    assert "Level must be one of A1, A2" in str(info.value)
    with pytest.raises(TutorError) as info:
        lookups.get_progress("A1", unit=9)
    assert "A1 has units 1 to 7" in str(info.value)


def test_get_progress_for_a2_has_eight_units(learner):
    result = lookups.get_progress("A2")
    assert result["topics"] == 56
    assert len(result["units"]) == 8
    assert result["next_topic"].startswith("A2-1.1 ")


def test_get_review_items_oldest_first_and_only_due(learner):
    result = lookups.get_review_items()
    # m001 and p001 are due on 2026-12-21; m002 is due in 2027, so it is not listed
    assert result["due_today_or_earlier"] == 2
    ids = [item["id"] for item in result["items"]]
    assert ids == ["m001", "p001"]


def test_get_review_items_count_is_checked(learner):
    with pytest.raises(TutorError):
        lookups.get_review_items(count=0)
    with pytest.raises(TutorError):
        lookups.get_review_items(count=21)


def test_get_mistakes_most_frequent_first(learner):
    result = lookups.get_mistakes()
    assert result["found"] == 2
    assert [m["id"] for m in result["mistakes"]] == ["m001", "m002"]


def test_get_mistakes_filters_by_topic_and_recent_days(learner):
    assert [m["id"] for m in lookups.get_mistakes(topic_id="A1-1.4")["mistakes"]] == ["m002"]
    # m001 last happened 2026-12-20; with 3 days (back to 2026-12-21) it is out of range
    assert lookups.get_mistakes(days=3)["found"] == 0
    # with 5 days (back to 2026-12-18) it is in range
    assert [m["id"] for m in lookups.get_mistakes(days=5)["mistakes"]] == ["m001"]


def test_get_mistakes_unknown_topic_says_what_to_do(learner):
    with pytest.raises(TutorError) as info:
        lookups.get_mistakes(topic_id="A1-9.2")
    assert "Topic A1-9.2 doesn't exist" in str(info.value)
    assert "get_progress" in str(info.value)


def test_get_session_history_newest_first_within_days(learner):
    result = lookups.get_session_history(days=7)  # back to 2026-12-17
    assert [s["date"] for s in result["sessions"]] == ["2026-12-20"]
    assert result["sessions"][0]["duration_minutes"] == 28
    assert lookups.get_session_history(days=2)["sessions"] == []


def test_get_session_history_days_is_checked(learner):
    with pytest.raises(TutorError):
        lookups.get_session_history(days=31)


def test_lookups_never_change_a_data_file(learner):
    before = _snapshot(learner)
    lookups.get_level()
    lookups.get_progress("A1")
    lookups.get_progress("A1", unit=2)
    lookups.get_review_items()
    lookups.get_mistakes()
    lookups.get_session_history()
    assert _snapshot(learner) == before
