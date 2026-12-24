"""Builds the fake learner in planner/fake_learner/, with dates counted back from today.

This is test data only. The real notebook is never opened. run.py copies this folder
for every run, so the template itself is never changed by a planner.
Run with: python make_notebook.py
"""

import json
import shutil
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "fake_learner"
TODAY = date.today()


def days_ago(n: int) -> str:
    return (TODAY - timedelta(days=n)).isoformat()


def write_json(path: Path, data) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "sessions").mkdir(parents=True)
    (OUT / "class-notes").mkdir()

    levels = {
        skill: {"cefr": None, "score": None, "tested": None, "evidence": None, "history": []}
        for skill in ("listening", "reading", "writing", "speaking")
    }
    write_json(OUT / "levels.json", levels)

    progress = {
        "A1-1.1": {"status": "mastered", "count": 4, "mastered_on": days_ago(12), "uses": [
            {"date": days_ago(20), "evidence": "Bonjour, vous allez bien ?"},
            {"date": days_ago(20), "evidence": "Bonjour Marie, ça va ?"},
            {"date": days_ago(12), "evidence": "Bonjour, comment allez-vous ?"},
            {"date": days_ago(12), "evidence": "Salut, ça va ?"},
        ]},
        "A1-1.2": {"status": "mastered", "count": 4, "mastered_on": days_ago(13), "uses": [
            {"date": days_ago(18), "evidence": "Je m'appelle Paul"},
            {"date": days_ago(18), "evidence": "Voici mon ami Luc"},
            {"date": days_ago(13), "evidence": "Je m'appelle Sara"},
            {"date": days_ago(13), "evidence": "Voici ma sœur"},
        ]},
        "A1-1.3": {"status": "mastered", "count": 4, "mastered_on": days_ago(11), "uses": [
            {"date": days_ago(16), "evidence": "Ça s'écrit P-A-U-L"},
            {"date": days_ago(16), "evidence": "Mon email, c'est paul at mail"},
            {"date": days_ago(11), "evidence": "Ça s'écrit S-A-R-A"},
            {"date": days_ago(11), "evidence": "Mon numéro, c'est zéro six"},
        ]},
        "A1-1.4": {"status": "learning", "count": 0, "mastered_on": None, "uses": []},
    }
    write_json(OUT / "progress.json", progress)

    mistakes = [
        {"id": "m001", "topic_id": "A1-1.4", "phrase": "Je es indien", "correction": "Je suis indien",
         "reason": "être: je suis, not je es", "times": 4,
         "dates": [days_ago(20), days_ago(15), days_ago(12), days_ago(10)],
         "next_review": days_ago(2), "review_step": 1},
        {"id": "m002", "topic_id": "A1-1.4", "phrase": "Tu est française", "correction": "Tu es française",
         "reason": "être: tu es", "times": 2, "dates": [days_ago(14), days_ago(11)],
         "next_review": days_ago(3), "review_step": 0},
        {"id": "m003", "topic_id": "A1-1.4", "phrase": "Il es médecin", "correction": "Il est médecin",
         "reason": "être: il est", "times": 2, "dates": [days_ago(11), days_ago(9)],
         "next_review": days_ago(1), "review_step": 0},
        {"id": "m004", "topic_id": "A1-1.5", "phrase": "Je suis pas français", "correction": "Je ne suis pas français",
         "reason": "ne... pas around the verb", "times": 1, "dates": [days_ago(8)],
         "next_review": days_ago(4), "review_step": 0},
        {"id": "m005", "topic_id": "A1-1.6", "phrase": "Je suis un consultant", "correction": "Je suis consultant",
         "reason": "no article with a job", "times": 1, "dates": [days_ago(7)],
         "next_review": days_ago(5), "review_step": 0},
        {"id": "m006", "topic_id": "A1-1.1", "phrase": "Bonjour, comment ça va vous ?", "correction": "Bonjour, comment allez-vous ?",
         "reason": "formal question", "times": 1, "dates": [days_ago(6)],
         "next_review": days_ago(6), "review_step": 0},
    ]
    write_json(OUT / "mistakes.json", mistakes)

    phrases = [
        {"id": "p001", "french": "Ça marche", "english": "That works", "topic_id": None,
         "added": days_ago(20), "next_review": days_ago(5), "review_step": 1},
        {"id": "p002", "french": "Bonne journée", "english": "Have a good day", "topic_id": "A1-1.1",
         "added": days_ago(19), "next_review": days_ago(3), "review_step": 1},
        {"id": "p003", "french": "Enchanté", "english": "Nice to meet you", "topic_id": "A1-1.1",
         "added": days_ago(18), "next_review": days_ago(4), "review_step": 0},
        {"id": "p004", "french": "À bientôt", "english": "See you soon", "topic_id": "A1-1.1",
         "added": days_ago(17), "next_review": days_ago(2), "review_step": 2},
        {"id": "p005", "french": "Ça s'écrit comment ?", "english": "How is it spelled?", "topic_id": "A1-1.3",
         "added": days_ago(16), "next_review": days_ago(1), "review_step": 0},
        {"id": "p006", "french": "Je m'appelle…", "english": "My name is…", "topic_id": "A1-1.2",
         "added": days_ago(15), "next_review": days_ago(2), "review_step": 1},
        {"id": "p007", "french": "Pas de problème", "english": "No problem", "topic_id": None,
         "added": days_ago(14), "next_review": days_ago(3), "review_step": 0},
        {"id": "p008", "french": "Je ne suis pas d'accord", "english": "I don't agree", "topic_id": "A1-1.5",
         "added": days_ago(13), "next_review": days_ago(6), "review_step": 0},
        {"id": "p009", "french": "Qu'est-ce que tu fais dans la vie ?", "english": "What do you do for work?",
         "topic_id": "A1-1.6", "added": days_ago(12), "next_review": days_ago(1), "review_step": 0},
    ]
    write_json(OUT / "phrases.json", phrases)

    write_json(OUT / "sessions" / f"{days_ago(9)}.json", [{
        "duration_minutes": 25,
        "completed": ["A1-1.3"],
        "skipped": ["A1-1.4"],
        "notes": "Ran out of time. Skipped A1-1.4 (être).",
    }])

    overdue = len(mistakes) + len(phrases)
    print(f"Fake learner written to {OUT}")
    print(f"Today: {TODAY.isoformat()}. Last session: {days_ago(9)}. Items due today or earlier: {overdue}.")


if __name__ == "__main__":
    main()
