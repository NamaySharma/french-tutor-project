"""Step 4: start the real server, call all 11 tools through MCP, and check the server won't start without a data folder.

The server runs as its own process, exactly as Claude Desktop will run it. It uses a temporary copy of
the fake learner, so sample-data/ is never changed.
"""

import asyncio
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from mcp import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
SAMPLE = ROOT / "sample-data"
EXPECTED_TOOLS = {
    "get_level", "get_progress", "get_review_items", "get_mistakes", "get_session_history",
    "log_mistake", "save_phrase", "record_review", "update_topic", "update_level", "save_session",
}


def _server_env(data_folder):
    env = dict(os.environ)
    env["PYTHONPATH"] = str(SRC)
    if data_folder is None:
        env.pop("FRENCH_TUTOR_DATA", None)
    else:
        env["FRENCH_TUTOR_DATA"] = str(data_folder)
    return env


def _tree_hash(folder: Path) -> str:
    digest = hashlib.sha256()
    for path in sorted(folder.rglob("*")):
        if path.is_file():
            digest.update(str(path.relative_to(folder)).encode())
            digest.update(path.read_bytes())
    return digest.hexdigest()


def _text(result) -> str:
    return "".join(block.text for block in result.content if hasattr(block, "text"))


async def _call(session, name, arguments):
    return await session.call_tool(name, arguments)


async def _run_all_tools(data_folder):
    params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "tutor_server"],
        env=_server_env(data_folder),
        cwd=str(ROOT),
    )
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            listed = await session.list_tools()
            names = {tool.name for tool in listed.tools}
            descriptions = {tool.name: tool.description or "" for tool in listed.tools}

            calls = {}
            calls["get_level"] = await _call(session, "get_level", {})
            calls["get_progress"] = await _call(session, "get_progress", {"level": "A1"})
            calls["get_progress_unit"] = await _call(session, "get_progress", {"level": "A1", "unit": 1})
            calls["get_review_items"] = await _call(session, "get_review_items", {"count": 5})
            calls["get_mistakes"] = await _call(session, "get_mistakes", {})
            calls["get_session_history"] = await _call(session, "get_session_history", {"days": 7})
            calls["log_mistake"] = await _call(session, "log_mistake", {
                "phrase": "Je vais au cinema",
                "correction": "Je vais au cinéma",
                "reason": "accent on cinéma",
                "topic_id": "A1-6.4",
            })
            calls["save_phrase"] = await _call(session, "save_phrase", {
                "french": "Bon appétit", "english": "Enjoy your meal",
            })
            calls["record_review"] = await _call(session, "record_review", {"item_id": "p001", "correct": True})
            calls["update_topic"] = await _call(session, "update_topic", {
                "topic_id": "A1-1.3", "event": "taught", "evidence": "explained spelling",
            })
            calls["update_level"] = await _call(session, "update_level", {
                "skill": "writing", "cefr": "A1", "score": 18,
                "evidence": "Level test, writing: wrote a 40-word message", "confirmed": True,
            })
            calls["save_session"] = await _call(session, "save_session", {
                "duration_minutes": 25, "completed": ["review"], "skipped": [], "notes": "end-to-end test",
            })
            # One deliberate bad call: the server must refuse and say why
            refused = await _call(session, "update_level", {
                "skill": "writing", "cefr": "A1", "score": 18, "evidence": "x", "confirmed": False,
            })
            return names, descriptions, calls, refused


def _run(data_folder):
    return asyncio.run(_run_all_tools(data_folder))


def test_all_11_tools_work_through_mcp(tmp_path):
    learner = tmp_path / "learner"
    shutil.copytree(SAMPLE, learner)
    sample_before = _tree_hash(SAMPLE)

    names, descriptions, calls, refused = _run(learner)

    assert names == EXPECTED_TOOLS
    for name in EXPECTED_TOOLS:
        assert "Use:" in descriptions[name], name
        assert "Don't use:" in descriptions[name], name

    for label, result in calls.items():
        assert not result.is_error, f"{label} failed: {_text(result)}"
        assert _text(result), f"{label} returned nothing"

    assert json.loads(_text(calls["get_level"]))["reading"]["level"] == "A1"
    assert "A1 Unit 1" in _text(calls["get_progress"])

    assert refused.is_error
    assert "Ask me first" in _text(refused)

    # The copy changed as expected; the real sample folder did not change at all
    progress = json.loads((learner / "progress.json").read_text(encoding="utf-8"))
    assert progress["A1-1.3"]["status"] == "learning"
    levels = json.loads((learner / "levels.json").read_text(encoding="utf-8"))
    assert levels["writing"]["cefr"] == "A1"
    mistakes = json.loads((learner / "mistakes.json").read_text(encoding="utf-8"))
    assert any(m["correction"] == "Je vais au cinéma" for m in mistakes)
    assert _tree_hash(SAMPLE) == sample_before


def test_16_server_refuses_to_start_without_data_folder():
    completed = subprocess.run(
        [sys.executable, "-m", "tutor_server"],
        env=_server_env(None),
        cwd=str(ROOT),
        input=b"",
        capture_output=True,
        timeout=30,
    )
    assert completed.returncode == 1
    assert completed.stdout == b""  # nothing on standard output
    assert b"FRENCH_TUTOR_DATA is not set" in completed.stderr
