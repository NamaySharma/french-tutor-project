"""Calls the model (Mistral chat API) and keeps count of tokens and cost. Standard library only."""

import json
import urllib.error
import urllib.request

from config import ENV_FILE, KEY_NAME, MODEL_NAME, MODEL_URL, PRICE_INPUT_PER_MILLION, PRICE_OUTPUT_PER_MILLION, TEMPERATURE


class ModelError(Exception):
    pass


def read_api_key() -> str:
    """Read the key from .env. Never print or log it."""
    if not ENV_FILE.exists():
        raise ModelError(f"No .env file found at {ENV_FILE}.")
    for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        name, value = line.split("=", 1)
        if name.strip() == KEY_NAME:
            value = value.strip().strip('"').strip("'")
            if value:
                return value
            raise ModelError(f"{KEY_NAME} is in .env but empty.")
    raise ModelError(f"{KEY_NAME} was not found in .env. Check the name on the key line in .env.")


def chat(api_key: str, messages: list, tools: list | None = None, response_format: dict | None = None) -> dict:
    """One model call. response_format is sent only when asked for (the plan itself)."""
    body = {
        "model": MODEL_NAME,
        "messages": messages,
        "temperature": TEMPERATURE,
    }
    if response_format:
        body["response_format"] = response_format
    if tools:
        body["tools"] = tools
        body["tool_choice"] = "auto"
    request = urllib.request.Request(
        MODEL_URL,
        data=json.dumps(body).encode("utf-8"),
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "planner-test/0.1",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        detail = error.read().decode("utf-8", "replace")[:500]
        raise ModelError(f"Mistral returned HTTP {error.code}: {detail}") from None
    except urllib.error.URLError as error:
        raise ModelError(f"Could not reach Mistral: {error.reason}") from None


class Usage:
    """Adds up tokens and cost over every model call in one run."""

    def __init__(self):
        self.calls = 0
        self.prompt_tokens = 0
        self.completion_tokens = 0

    def add(self, response: dict) -> None:
        usage = response.get("usage") or {}
        self.calls += 1
        self.prompt_tokens += int(usage.get("prompt_tokens", 0))
        self.completion_tokens += int(usage.get("completion_tokens", 0))

    def as_dict(self) -> dict:
        cost = (
            self.prompt_tokens * PRICE_INPUT_PER_MILLION
            + self.completion_tokens * PRICE_OUTPUT_PER_MILLION
        ) / 1_000_000
        return {
            "calls": self.calls,
            "prompt_tokens": self.prompt_tokens,
            "completion_tokens": self.completion_tokens,
            "cost_usd": round(cost, 8),
        }
