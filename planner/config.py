"""Settings for both planners. Change the model here, not inside a planner."""

import os
from pathlib import Path

# The model. Dated names, so results don't change when the "latest" alias moves.
# Set PLANNER_MODEL to use another model for one run; the default is the first test's model.
MODEL_NAME = os.environ.get("PLANNER_MODEL", "ministral-3b-2512")
MODEL_URL = "https://api.mistral.ai/v1/chat/completions"
TEMPERATURE = 0

# Name of the key line in .env. Must match the file exactly.
KEY_NAME = "MISTRAL_API_KEY"

# Price in US dollars per million tokens, (input, output), from Mistral's model pages.
# A local model costs 0.
MODEL_PRICES = {
    "ministral-3b-2512": (0.10, 0.10),
    "mistral-small-2603": (0.15, 0.60),  # Small 4, dated alias from the model page
    "mistral-small-4-0-26-03": (0.15, 0.60),  # rejected by the API on 24 Dec 2026
}
if MODEL_NAME not in MODEL_PRICES:
    raise SystemExit(f"No price set for model {MODEL_NAME} in config.py. Add it to MODEL_PRICES.")
PRICE_INPUT_PER_MILLION, PRICE_OUTPUT_PER_MILLION = MODEL_PRICES[MODEL_NAME]

# The only tools a planner may call. Enforced in tools.py.
ALLOWED_TOOLS = (
    "get_level",
    "get_progress",
    "get_review_items",
    "get_mistakes",
    "get_session_history",
)
MAX_LOOKUPS = 5          # agent only; each tool call counts as one
MAX_MODEL_TURNS = 10     # safety stop for the agent loop
DEFAULT_MINUTES = 30     # used when the request gives no time

PROJECT_ROOT = Path(__file__).resolve().parents[1]
ENV_FILE = PROJECT_ROOT / ".env"
SERVER_DIR = PROJECT_ROOT / "mcp-server"
SERVER_PYTHON = SERVER_DIR / ".venv" / "Scripts" / "python.exe"
SYLLABUS_FILE = PROJECT_ROOT / "syllabus" / "a1-a2" / "syllabus.md"
