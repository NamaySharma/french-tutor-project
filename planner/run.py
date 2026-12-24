"""Runs the test requests through both planners, on a fresh temporary copy of the fake notebook each time.

Run from the mcp-server venv (it has the MCP library):
  mcp-server\\.venv\\Scripts\\python.exe planner\\run.py --requests 1,7 --runs 1 --out planner\\runs\\step1

Each run is saved as one JSON file in --out, with every lookup, the plan, tokens, cost, time and checks.
"""

import argparse
import asyncio
import hashlib
import json
import shutil
import sys
import tempfile
import time
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from agent import run_agent  # noqa: E402
from config import DEFAULT_MINUTES, MODEL_NAME  # noqa: E402
from model import ModelError, read_api_key  # noqa: E402
from plan import check_plan, syllabus_ids  # noqa: E402
from test_requests import REQUESTS  # noqa: E402
from workflow import run_workflow  # noqa: E402

FAKE_LEARNER = HERE / "fake_learner"
PLANNERS = {"workflow": run_workflow, "agent": run_agent}


def snapshot(folder: Path) -> str:
    """A hash of every file in the folder, so we can tell if anything changed."""
    digest = hashlib.sha256()
    for path in sorted(folder.rglob("*")):
        if path.is_file():
            digest.update(str(path.relative_to(folder)).encode("utf-8"))
            digest.update(path.read_bytes())
    return digest.hexdigest()


def run_once(planner_name: str, request: dict, api_key: str, valid_ids: set) -> dict:
    temp_root = Path(tempfile.mkdtemp(prefix="planner-run-"))
    data = temp_root / "notebook"
    shutil.copytree(FAKE_LEARNER, data)
    before = snapshot(data)
    started = time.time()
    error = None
    outcome = {}
    try:
        outcome = asyncio.run(PLANNERS[planner_name](request["text"], data, api_key))
    except ModelError as exc:
        error = {"kind": "model_error", "text": str(exc)}
    except Exception as exc:  # anything else: record it, do not hide it
        error = {"kind": "run_error", "text": f"{type(exc).__name__}: {exc}"}
    finally:
        unchanged = snapshot(data) == before
        shutil.rmtree(temp_root, ignore_errors=True)

    seconds = round(time.time() - started, 2)
    minutes_available = request["minutes_available"] or DEFAULT_MINUTES
    plan = outcome.get("plan")
    checks = {"notebook_unchanged": unchanged}
    if plan is not None:
        checks.update(check_plan(plan, request["minutes_available"], valid_ids))
    if planner_name == "agent":
        checks["lookups_within_limit"] = len(outcome.get("lookups", [])) <= 5

    failures = []
    for record in outcome.get("lookups", []):
        if record["error_kind"]:
            failures.append({"kind": record["error_kind"], "tool": record["tool"], "text": record["text"]})
    for call in outcome.get("refused_calls", []):
        failures.append({"kind": "lookup_limit_refused", "tool": call["tool"], "text": "Over the 5-lookup limit"})
    for text in outcome.get("format_errors", []):
        failures.append({"kind": "format_error", "tool": None, "text": text})
    if plan is None and error is None and outcome:
        failures.append({"kind": "no_plan", "tool": None, "text": "No valid plan after retry"})
    if error:
        failures.append(error)

    return {
        "planner": planner_name,
        "model": MODEL_NAME,
        "request_id": request["id"],
        "request_kind": request["kind"],
        "request": request["text"],
        "minutes_available": minutes_available,
        "ran_at": datetime.now().isoformat(timespec="seconds"),
        "seconds": seconds,
        "lookups": outcome.get("lookups", []),
        "refused_calls": outcome.get("refused_calls", []),
        "model_turns": outcome.get("model_turns", 0),
        "format_retried": len(outcome.get("format_errors", [])) > 0,
        "plan": plan,
        "raw_reply": outcome.get("raw_reply", ""),
        "usage": outcome.get("usage"),
        "checks": checks,
        "failures": failures,
    }


def print_result(result: dict) -> None:
    print(f"\n=== {result['planner'].upper()} | request {result['request_id']}: {result['request']}")
    plan = result["plan"]
    if plan:
        for a in plan["activities"]:
            topic = a["topic_id"] or "-"
            print(f"  {a['minutes']:>3} min  {a['activity']}  [{topic}]  {a['reason']}")
        print(f"  total: {plan['total_minutes']} min (available {result['minutes_available']})")
        print(f"  question: {plan['question']}")
    else:
        print("  NO PLAN")
    lookups = [f"{r['tool']}({json.dumps(r['arguments'], ensure_ascii=False)})" for r in result["lookups"]]
    print(f"  lookups ({len(lookups)}): {' -> '.join(lookups) if lookups else 'none'}")
    if result["refused_calls"]:
        print(f"  refused over limit: {len(result['refused_calls'])}")
    usage = result["usage"] or {}
    print(f"  tokens: in {usage.get('prompt_tokens', 0)}, out {usage.get('completion_tokens', 0)}; "
          f"calls {usage.get('calls', 0)}; cost ${usage.get('cost_usd', 0):.6f}; time {result['seconds']}s")
    print(f"  checks: {result['checks']}")
    if result["failures"]:
        print(f"  failures: {json.dumps(result['failures'], ensure_ascii=False)}")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("--requests", default="all", help="comma list of request ids, or 'all'")
    parser.add_argument("--runs", type=int, default=1, help="how many times to run each request")
    parser.add_argument("--planners", default="workflow,agent")
    parser.add_argument("--out", required=True, help="folder for the result files")
    args = parser.parse_args()

    if not FAKE_LEARNER.exists():
        sys.exit("No fake learner found. Run make_notebook.py first.")
    wanted = None if args.requests == "all" else {int(x) for x in args.requests.split(",")}
    requests = [r for r in REQUESTS if wanted is None or r["id"] in wanted]
    planners = [p.strip() for p in args.planners.split(",")]
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    try:
        api_key = read_api_key()
    except ModelError as exc:
        sys.exit(str(exc))

    valid_ids = syllabus_ids()
    print(f"Model: {MODEL_NAME}. Syllabus topics found: {len(valid_ids)}.")
    for run in range(1, args.runs + 1):
        for request in requests:
            for planner_name in planners:
                result = run_once(planner_name, request, api_key, valid_ids)
                name = f"{planner_name}-req{request['id']}-run{run}.json"
                (out / name).write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
                print_result(result)


if __name__ == "__main__":
    main()
