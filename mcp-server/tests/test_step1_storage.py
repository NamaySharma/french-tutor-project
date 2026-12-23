"""Step 1: the syllabus loads, and data files are created, read and saved safely."""

import unicodedata

import pytest

from tutor_server import storage
from tutor_server.storage import TutorError, atomic_write_json, clean_text, read_json
from tutor_server.syllabus import SYLLABUS_PATH, load_syllabus


# Test 1: the syllabus loads with 51 A1 topics and 56 A2 topics
def test_01_syllabus_loads_51_a1_and_56_a2_topics():
    syllabus = load_syllabus()
    a1 = [t for t in syllabus.topics if t.level == "A1"]
    a2 = [t for t in syllabus.topics if t.level == "A2"]
    assert len(a1) == 51
    assert len(a2) == 56
    assert a1[0].id == "A1-1.1" and a1[-1].id == "A1-7.7"
    assert a2[0].id == "A2-1.1" and a2[-1].id == "A2-8.7"
    assert syllabus.unit_names[("A1", 1)] == "First contact"
    assert syllabus.by_id["A1-7.5"].kind == "Grammar"
    assert syllabus.by_id["A1-7.5"].skills == ("S", "W")


def test_syllabus_file_is_the_one_in_the_repo():
    assert SYLLABUS_PATH.name == "syllabus.md"
    assert SYLLABUS_PATH.parent.name == "a1-a2"
    assert SYLLABUS_PATH.exists()


# Test 11: é, ç and œ are the same after saving and loading
def test_11_accents_survive_save_and_load(tmp_path):
    path = tmp_path / "phrases.json"
    data = [{"french": "Très bien, c'est déjà fait : œuvre, garçon, ça marche"}]
    atomic_write_json(path, data)
    assert read_json(path) == data


def test_11_decomposed_accents_are_stored_in_the_same_form():
    decomposed = unicodedata.normalize("NFD", "été ça œuf")
    cleaned = clean_text(decomposed, "french")
    assert cleaned == "été ça œuf"
    assert unicodedata.is_normalized("NFC", cleaned)


def test_11_written_file_is_utf8_and_not_escaped(tmp_path):
    path = tmp_path / "phrases.json"
    atomic_write_json(path, [{"french": "é ç œ"}])
    raw = path.read_bytes().decode("utf-8")
    assert "é ç œ" in raw  # stored as real characters, not \u escapes


# Test 12: a broken file gives a clear error and is left untouched
def test_12_broken_file_gives_clear_error_and_is_untouched(tmp_path):
    path = tmp_path / "mistakes.json"
    broken = b'[ { "id": "m001", "phrase": '  # cut off half way
    path.write_bytes(broken)
    with pytest.raises(TutorError) as info:
        read_json(path)
    message = str(info.value)
    assert "mistakes.json is not valid JSON" in message
    assert "Nothing was changed" in message
    assert path.read_bytes() == broken


def test_failed_write_leaves_the_old_file_in_place(tmp_path, monkeypatch):
    path = tmp_path / "progress.json"
    atomic_write_json(path, {"A1-1.1": {"status": "learning", "count": 1}})
    before = path.read_bytes()

    def boom(src, dst):
        raise OSError("disk went away")

    monkeypatch.setattr(storage.os, "replace", boom)
    with pytest.raises(TutorError):
        atomic_write_json(path, {"A1-1.1": {"status": "mastered", "count": 4}})
    assert path.read_bytes() == before
    assert not (tmp_path / "progress.json.tmp").exists()


def test_missing_files_are_created_empty(tmp_path):
    storage.ensure_data_files(tmp_path)
    assert read_json(tmp_path / "levels.json")["writing"]["cefr"] is None
    assert read_json(tmp_path / "progress.json") == {}
    assert read_json(tmp_path / "mistakes.json") == []
    assert read_json(tmp_path / "phrases.json") == []
    assert (tmp_path / "sessions").is_dir()


def test_existing_files_are_not_overwritten_by_ensure(tmp_path):
    atomic_write_json(tmp_path / "mistakes.json", [{"id": "m001"}])
    storage.ensure_data_files(tmp_path)
    assert read_json(tmp_path / "mistakes.json") == [{"id": "m001"}]


def test_data_dir_not_set_is_refused(monkeypatch):
    monkeypatch.delenv(storage.DATA_ENV, raising=False)
    with pytest.raises(TutorError) as info:
        storage.data_dir()
    assert "FRENCH_TUTOR_DATA is not set" in str(info.value)


def test_data_dir_missing_folder_is_refused(monkeypatch, tmp_path):
    monkeypatch.setenv(storage.DATA_ENV, str(tmp_path / "does-not-exist"))
    with pytest.raises(TutorError) as info:
        storage.data_dir()
    assert "does not exist" in str(info.value)


def test_empty_text_is_refused():
    with pytest.raises(TutorError) as info:
        clean_text("   ", "phrase")
    assert "phrase is empty" in str(info.value)
