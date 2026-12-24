"""Connects to the real MCP server over stdio and exposes only the lookup tools.

The server's own tool names, descriptions and input schemas are passed on unchanged.
"""

import json
import os
import time
from contextlib import asynccontextmanager

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from config import ALLOWED_TOOLS, SERVER_DIR, SERVER_PYTHON


@asynccontextmanager
async def server_session(data_dir):
    """Start the MCP server on a copy of the notebook and yield a connected session."""
    env = dict(os.environ)
    env["FRENCH_TUTOR_DATA"] = str(data_dir)
    env["PYTHONPATH"] = str(SERVER_DIR / "src")
    env["PYTHONIOENCODING"] = "utf-8"
    params = StdioServerParameters(
        command=str(SERVER_PYTHON),
        args=["-m", "tutor_server"],
        env=env,
        cwd=str(SERVER_DIR),
    )
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            yield session


async def lookup_tools(session) -> list:
    """The 5 lookup tools in the format the model API expects, from the server's own definitions."""
    listed = await session.list_tools()
    tools = []
    for tool in listed.tools:
        if tool.name in ALLOWED_TOOLS:
            tools.append({
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description,
                    "parameters": tool.input_schema,
                },
            })
    found = {t["function"]["name"] for t in tools}
    missing = set(ALLOWED_TOOLS) - found
    if missing:
        raise RuntimeError(f"The server does not offer these lookup tools: {sorted(missing)}")
    return tools


async def run_lookup(session, name, arguments) -> dict:
    """Run one lookup. Returns a record of what happened, including any error."""
    record = {"tool": name, "arguments": arguments, "ok": False, "error_kind": None, "text": None}
    started = time.time()
    if name not in ALLOWED_TOOLS:
        record["error_kind"] = "tool_not_available"
        record["text"] = f"Tool '{name}' does not exist. Available lookups: {', '.join(ALLOWED_TOOLS)}."
    elif not isinstance(arguments, dict):
        record["error_kind"] = "wrong_input"
        record["text"] = "The arguments were not a JSON object."
    else:
        try:
            result = await session.call_tool(name, arguments)
            text = "\n".join(c.text for c in result.content if getattr(c, "text", None) is not None)
            record["text"] = text
            if result.is_error:
                record["error_kind"] = "wrong_input"
            else:
                record["ok"] = True
        except Exception as error:  # the server rejected the call (for example, bad input)
            record["error_kind"] = "wrong_input"
            record["text"] = f"The server rejected the call: {error}"
    record["seconds"] = round(time.time() - started, 3)
    return record


def as_json_text(record: dict) -> str:
    """What the model sees for one lookup."""
    if record["ok"]:
        return record["text"]
    return json.dumps({"error": record["text"]}, ensure_ascii=False)
