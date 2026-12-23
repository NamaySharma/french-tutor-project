"""Safe reading and writing of the learner's JSON data files.

Decisions (see SPEC.md section 6):
- Every read and write uses UTF-8, so accents survive on Windows.
- Writes go to a temporary file first, then replace the real file in one step,
  so a crash cannot leave half a file.
- If a file cannot be read (bad JSON), we raise an error and do not touch it.
- Text is normalised to Unicode NFC on the way in, so "é" typed as one character
  and "é" typed as "e" + accent are stored the same way.
"""

import json
import os
import unicodedata
from datetime import date
from pathlib import Path

from mcp.server.mcpserver.exceptions import ToolError

DATA_ENV = "FRENCH_TUTOR_DATA"
SKILLS = ("listening", "reading", "writing", "speaking")


class TutorError(ToolError):
    """An error with a message that says what went wrong and what to do next.

    It subclasses the MCP library's ToolError on purpose: the library then sends our message to
    Claude as the reason for the refusal. Any other exception would be replaced by a generic
    "Error executing tool" message, and the reason would be lost."""


def data_dir() -> Path:
    """Return the data folder from FRENCH_TUTOR_DATA. Never falls back to sample data."""
    raw = os.environ.get(DATA_ENV, "").strip()
    if not raw:
        raise TutorError(
            f"{DATA_ENV} is not set. Set it to your data folder (outside the project), "
            "then restart the server."
        )
    folder = Path(raw)
    if not folder.is_dir():
        raise TutorError(
            f"The data folder {folder} does not exist. Create it, then restart the server."
        )
    return folder


def _default_levels() -> dict:
    return {
        skill: {"cefr": None, "score": None, "tested": None, "evidence": None, "history": []}
        for skill in SKILLS
    }


# File name -> function that makes its empty default content.
DEFAULTS = {
    "levels.json": _default_levels,
    "progress.json": dict,
    "mistakes.json": list,
    "phrases.json": list,
}


def atomic_write_json(path: Path, data) -> None:
    """Write JSON to a temporary file, then swap it in. The real file is never half-written."""
    text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    tmp = path.with_name(path.name + ".tmp")
    try:
        with open(tmp, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, path)
    except OSError as error:
        if tmp.exists():
            tmp.unlink()
        raise TutorError(
            f"Could not save {path.name} ({error}). The file was not changed. "
            "Check the data folder is writable, then try again."
        ) from error


def read_json(path: Path):
    """Read a JSON file. A missing file gives its empty default. A broken file raises an error."""
    if not path.exists():
        maker = DEFAULTS.get(path.name)
        if maker is None:
            raise TutorError(f"{path.name} is missing from the data folder.")
        return maker()
    try:
        with open(path, encoding="utf-8") as handle:
            return json.load(handle)
    except json.JSONDecodeError as error:
        raise TutorError(
            f"{path.name} is not valid JSON (line {error.lineno}, column {error.colno}). "
            "Nothing was changed. Fix the file or restore it from a backup, then try again."
        ) from error
    except OSError as error:
        raise TutorError(
            f"Could not read {path.name} ({error}). Nothing was changed. Check the file, then try again."
        ) from error


def ensure_data_files(folder: Path) -> None:
    """Create any missing data file with its empty default, and the sessions folder."""
    for name, maker in DEFAULTS.items():
        path = folder / name
        if not path.exists():
            atomic_write_json(path, maker())
    (folder / "sessions").mkdir(exist_ok=True)


def clean_text(value, field: str) -> str:
    """Check a piece of text from Claude: must be a non-empty string. Stored in NFC form."""
    if not isinstance(value, str):
        raise TutorError(f"{field} must be text. Send it as a string.")
    cleaned = unicodedata.normalize("NFC", value).strip()
    if not cleaned:
        raise TutorError(f"{field} is empty. Give it some text.")
    return cleaned


def today() -> date:
    """Today's date. Kept in one place so tests can replace it."""
    return date.today()
