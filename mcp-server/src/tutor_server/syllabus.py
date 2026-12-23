"""Reads the fixed syllabus (syllabus/a1-a2/syllabus.md). The server only reads it, never writes it."""

import re
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from .storage import TutorError

# mcp-server/src/tutor_server/syllabus.py -> project root is three levels up from src/
SYLLABUS_PATH = Path(__file__).resolve().parents[3] / "syllabus" / "a1-a2" / "syllabus.md"

_UNIT_HEADING = re.compile(r"^## A([12]) Unit (\d+): (.+)$")
_TOPIC_ID = re.compile(r"^A([12])-(\d+)\.(\d+)$")


@dataclass(frozen=True)
class Topic:
    id: str        # e.g. "A1-7.5"
    level: str     # "A1" or "A2"
    unit: int      # 1..7 for A1, 1..8 for A2
    name: str
    kind: str      # Can-do, Grammar, Words or Sounds
    skills: tuple  # e.g. ("S", "W"); L = listening, R = reading, S = speaking, W = writing


@dataclass(frozen=True)
class Syllabus:
    topics: tuple   # every topic, in syllabus order
    by_id: dict     # topic id -> Topic
    unit_names: dict  # (level, unit) -> unit name

    def levels(self):
        return sorted({t.level for t in self.topics})


def _parse(text: str) -> Syllabus:
    topics = []
    unit_names = {}
    current_level = None
    current_unit = None
    for line in text.splitlines():
        heading = _UNIT_HEADING.match(line)
        if heading:
            current_level = f"A{heading.group(1)}"
            current_unit = int(heading.group(2))
            unit_names[(current_level, current_unit)] = heading.group(3).strip()
            continue
        if not line.startswith("| A"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 5 or not _TOPIC_ID.match(cells[0]):
            continue  # a table row that is not a topic, e.g. the checkpoint tables
        topic_id, name, _example, kind, skills = cells
        match = _TOPIC_ID.match(topic_id)
        level = f"A{match.group(1)}"
        if level != current_level or int(match.group(2)) != current_unit:
            raise TutorError(
                f"Syllabus row {topic_id} is under the wrong unit heading. Check syllabus.md."
            )
        topics.append(
            Topic(
                id=topic_id,
                level=level,
                unit=current_unit,
                name=name,
                kind=kind,
                skills=tuple(s.strip() for s in skills.split()),
            )
        )
    if not topics:
        raise TutorError("No topics found in syllabus.md. Check the file has its unit tables.")
    seen = set()
    for topic in topics:
        if topic.id in seen:
            raise TutorError(f"Topic {topic.id} appears twice in syllabus.md. Each ID must be unique.")
        seen.add(topic.id)
    return Syllabus(
        topics=tuple(topics),
        by_id={t.id: t for t in topics},
        unit_names=unit_names,
    )


@lru_cache(maxsize=1)
def load_syllabus(path: Path = SYLLABUS_PATH) -> Syllabus:
    """Load and check the syllabus once. Raises TutorError if the file is missing or wrong."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as error:
        raise TutorError(
            f"Could not read the syllabus at {path} ({error}). Check the file is in syllabus/a1-a2/."
        ) from error
    return _parse(text)
