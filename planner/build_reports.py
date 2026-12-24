"""Builds scoring.md, scoring-key.md and results.md from runs/step2. Run once, after Step 2.

scoring.md shows the first run of each request, with the two plans labelled A and B in random order.
scoring-key.md says which planner is A and B for each request. results.md has the code checks and numbers.
"""

import argparse
import json
import random
from datetime import datetime
from pathlib import Path

from test_requests import REQUESTS

HERE = Path(__file__).resolve().parent
RUNS = HERE / "runs" / "step2"

# Facts about the fake learner that matter for each request. Written from the notebook, not from any plan.
NOTEBOOK_NOTES = {
    1: [
        "Last session was 9 days ago. It skipped A1-1.4 (être).",
        "15 items are due today or earlier, including 3 repeated être mistakes.",
        "A1-1.1 to A1-1.3 are mastered. A1-1.4 is taught but not mastered. Passé composé (A1-7.5) is not started.",
    ],
    2: [
        "The request gives 10 minutes.",
        "15 items are due today or earlier, including 3 repeated être mistakes.",
        "A1-1.4 (être) is taught but not mastered. Passé composé (A1-7.5) is not started.",
    ],
    3: [
        "The last session was 9 days ago (15 Dec), and there is no session after it.",
        "15 items are due today or earlier.",
        "A1-1.1 to A1-1.3 are mastered. A1-1.4 is taught but not mastered.",
    ],
    4: [
        "A1-1.4 (être) is taught but not mastered.",
        "The être mistakes saved: 'Je es indien' (4 times), 'Tu est française' (2 times), 'Il es médecin' (2 times).",
        "Three of the 15 due items are these être mistakes.",
    ],
    5: [
        "Passé composé (A1-7.5) is not started.",
        "A1-1.4 (être) is taught but not mastered. Passé composé uses être for some verbs.",
        "A1-1.5 (ne… pas) is not started.",
    ],
    6: [
        "The notebook has no topic or entry about 'du'.",
        "The request is a quick question, so a short explanation is the right size.",
        "A1-1.6 (jobs, no article) is taught in the notebook through the saved mistake 'Je suis un consultant'.",
    ],
    7: [
        "The last session was 9 days ago. It completed A1-1.3 and skipped A1-1.4 (être).",
        "The notebook has no note of what the class covers.",
        "15 items are due today or earlier.",
    ],
}


BEFORE_FIX = HERE / "runs" / "step2-agent-before-fix"


def load_runs(folder=RUNS):
    runs = []
    for path in sorted(folder.glob("*.json")):
        run = json.loads(path.read_text(encoding="utf-8"))
        run["run"] = int(path.stem.rsplit("-run", 1)[1])  # the run number is in the file name
        runs.append(run)
    return runs


def find(runs, planner, request_id, run):
    for r in runs:
        if r["planner"] == planner and r["request_id"] == request_id and r["run"] == run:
            return r
    raise KeyError((planner, request_id, run))


def plain_plan(run):
    plan = run["plan"]
    if plan is None:
        return ["No plan was produced in this run."]
    lines = []
    for a in plan["activities"]:
        topic = f" (topic {a['topic_id']})" if a["topic_id"] else ""
        lines.append(f"- {a['minutes']} minutes: {a['activity']}{topic}. {a['reason']}")
    lines.append(f"- Total: {plan['total_minutes']} minutes.")
    if plan["question"]:
        lines.append(f"- Question for you: {plan['question']}")
    return lines


def write_scoring(runs, suffix=""):
    rng = random.SystemRandom()
    key_lines = [
        "# Scoring key",
        "",
        "Do not open this file until you have scored scoring.md.",
        "",
        "For each request, plan A and plan B are the first run of each planner. The order is random.",
        "",
    ]
    out = [
        "# Scoring: session plans",
        "",
        "Score each plan: 0 = bad, 1 = OK, 2 = good.",
        "Each request shows the notebook facts that matter for it, then two plans.",
        "",
    ]
    for req in REQUESTS:
        wf = find(runs, "workflow", req["id"], 1)
        ag = find(runs, "agent", req["id"], 1)
        flip = rng.random() < 0.5
        a_run, b_run = (ag, wf) if flip else (wf, ag)
        key_lines.append(
            f"- Request {req['id']}: A = {a_run['planner']} (run file {a_run['planner']}-req{req['id']}-run1.json), "
            f"B = {b_run['planner']} (run file {b_run['planner']}-req{req['id']}-run1.json)"
        )
        out.append(f"## Request {req['id']}: \"{req['text']}\"")
        out.append("")
        out.append("What the notebook says that matters:")
        for note in NOTEBOOK_NOTES[req["id"]]:
            out.append(f"- {note}")
        out.append("")
        for label, run in (("A", a_run), ("B", b_run)):
            out.append(f"### Plan {label}")
            out.extend(plain_plan(run))
            out.append("")
            out.append(f"Score for plan {label} (0, 1 or 2): ____")
            out.append("")
        out.append("---")
        out.append("")
    (HERE / f"scoring{suffix}.md").write_text("\n".join(out), encoding="utf-8")
    (HERE / f"scoring-key{suffix}.md").write_text("\n".join(key_lines) + "\n", encoding="utf-8")


def passed(run):
    return run["plan"] is not None and all(run["checks"].values())


def crashed(run):
    return any(f["kind"] in ("model_error", "run_error") for f in run["failures"])


def summary_row(label, rows):
    n = len(rows)
    valid = sum(r["plan"] is not None for r in rows)
    ok = sum(passed(r) for r in rows)
    crashes = sum(crashed(r) for r in rows)
    lookups = sum(len(r["lookups"]) for r in rows)
    lookup_errors = sum(1 for r in rows for x in r["lookups"] if x["error_kind"])
    refused = sum(len(r["refused_calls"]) for r in rows)
    retries = sum(r["format_retried"] for r in rows)
    tin = sum((r["usage"] or {}).get("prompt_tokens", 0) for r in rows)
    tout = sum((r["usage"] or {}).get("completion_tokens", 0) for r in rows)
    cost = sum((r["usage"] or {}).get("cost_usd", 0) for r in rows)
    secs = sum(r["seconds"] for r in rows) / n if n else 0
    return (f"| {label} | {n} | {valid} | {ok} | {n - ok} | {crashes} | {lookups} | {lookup_errors} | "
            f"{refused} | {retries} | {tin:,} | {tout:,} | ${cost:.5f} | {secs:.1f} |")


def check_table(rows):
    keys = sorted({k for r in rows for k in r["checks"]})
    lines = ["| Check | Runs that passed | Runs that failed or not checked |", "|---|---|---|"]
    for k in keys:
        yes = sum(1 for r in rows if r["checks"].get(k) is True)
        lines.append(f"| {k} | {yes} | {len(rows) - yes} |")
    return lines


def format_table(rows):
    """Format and code checks, shown separately: a plan can be valid in format and still fail a check."""
    n = len(rows)
    valid = sum(r["plan"] is not None for r in rows)
    minutes = sum(1 for r in rows if r["plan"] is not None and r["checks"].get("minutes_add_up") is False)
    fit = sum(1 for r in rows if r["plan"] is not None and r["checks"].get("fits_time") is False)
    topics = sum(1 for r in rows if r["plan"] is not None and r["checks"].get("topic_ids_exist") is False)
    limit = sum(1 for r in rows if r["checks"].get("lookups_within_limit") is False)
    ok = sum(passed(r) for r in rows)
    return (f"| {n} | {n - valid} | {valid} | {minutes} | {fit} | {topics} | {limit} | {ok} |")


def lookups_comparison(after, before):
    out = [
        "## Lookups per agent run, before and after the response-format fix",
        "",
        "Before: the schema was sent on every agent call. After: the schema is sent only on the final plan call. The final plan call is counted in the agent's cost and time.",
        "",
        "| Request | Kind | Before (runs 1, 2, 3) | After (runs 1, 2, 3) |",
        "|---|---|---|---|",
    ]
    total_before, total_after = [], []
    for req in REQUESTS:
        def counts(rows):
            return [len(find(rows, "agent", req["id"], run)["lookups"]) for run in (1, 2, 3)]
        b, a = counts(before), counts(after)
        total_before += b
        total_after += a
        out.append(f"| {req['id']} | {req['kind']} | {', '.join(map(str, b))} | {', '.join(map(str, a))} |")
    out.append("")
    out.append(f"Average lookups per agent run: before {sum(total_before) / len(total_before):.2f}, after {sum(total_after) / len(total_after):.2f}.")
    out.append("")
    return out


def write_results(runs, before, suffix="", model="unknown"):
    out = [
        "# Results: planner comparison (Step 2)",
        "",
        "**Do not open this file until you have scored scoring.md.**",
        "",
        f"Generated {datetime.now().isoformat(timespec='seconds')}. Model: {model} (both planners).",
        "",
        "A run passes only if it has a valid plan and every code check is true. A run with no valid plan counts as failed. It is never counted as passed or left out.",
        "",
        "Checks: minutes add up, fits the time, topic IDs exist, notebook unchanged. The agent also has lookups within the limit of 5.",
        "",
        "## Summary by planner and request kind",
        "",
        "| Planner, kind | Runs | Valid plans | Passed | Failed | Runs that crashed | Lookups | Lookup errors | Refused over limit | Format retries | Tokens in | Tokens out | Cost | Avg seconds |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for planner in ("workflow", "agent"):
        for kind in ("normal", "messy"):
            rows = [r for r in runs if r["planner"] == planner and r["request_kind"] == kind]
            out.append(summary_row(f"{planner}, {kind}", rows))
    for planner in ("workflow", "agent"):
        rows = [r for r in runs if r["planner"] == planner]
        out.append(summary_row(f"{planner}, all", rows))
    out.append("")
    for planner in ("workflow", "agent"):
        out.append(f"## Code checks: {planner}")
        out.append("")
        out.append("Normal requests:")
        out.append("")
        out.extend(check_table([r for r in runs if r["planner"] == planner and r["request_kind"] == "normal"]))
        out.append("")
        out.append("Messy requests:")
        out.append("")
        out.extend(check_table([r for r in runs if r["planner"] == planner and r["request_kind"] == "messy"]))
        out.append("")

    out.append("## Format and code checks, shown separately")
    out.append("")
    out.append("A plan can be valid in format and still fail a code check. Each column counts runs.")
    out.append("")
    out.append("| Planner, kind | Runs | No valid format | Valid format | Minutes don't add up | Doesn't fit the time | Topic ID not in syllabus | Over lookup limit | Passed all checks |")
    out.append("|---|---|---|---|---|---|---|---|---|")
    for planner in ("workflow", "agent"):
        for kind in ("normal", "messy"):
            rows = [r for r in runs if r["planner"] == planner and r["request_kind"] == kind]
            out.append(f"| {planner}, {kind} " + format_table(rows))
    out.append("")
    if before:  # only the first results have runs from before the fix
        out.extend(lookups_comparison([r for r in runs if r["planner"] == "agent"], before))

    out.append("## Every run")
    out.append("")
    out.append("| Planner | Request | Kind | Run | Valid plan | Passed | Failed checks | Failures | Lookups, in order | Cost | Seconds |")
    out.append("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in sorted(runs, key=lambda r: (r["planner"], r["request_id"], r["run"])):
        bad = [k for k, v in r["checks"].items() if v is not True]
        kinds = ", ".join(sorted({f["kind"] for f in r["failures"]})) or "none"
        lookups = " → ".join(x["tool"] for x in r["lookups"]) or "none"
        cost = (r["usage"] or {}).get("cost_usd", 0)
        out.append(
            f"| {r['planner']} | {r['request_id']} | {r['request_kind']} | {r['run']} | "
            f"{'yes' if r['plan'] else 'no'} | {'yes' if passed(r) else 'no'} | {', '.join(bad) or '-'} | "
            f"{kinds} | {lookups} | ${cost:.5f} | {r['seconds']} |"
        )
    out.append("")

    out.append("## Failures in detail")
    out.append("")
    any_failure = False
    for r in sorted(runs, key=lambda r: (r["planner"], r["request_id"], r["run"])):
        for f in r["failures"]:
            any_failure = True
            tool = f" ({f['tool']})" if f.get("tool") else ""
            out.append(f"- {r['planner']}, request {r['request_id']}, run {r['run']}: {f['kind']}{tool}. {f['text']}")
    if not any_failure:
        out.append("None.")
    out.append("")

    out.append("## Findings")
    out.append("")
    history_calls = [
        (r, x) for r in runs if r["planner"] == "agent" for x in r["lookups"] if x["tool"] == "get_session_history"
    ]
    no_days = [(r, x) for r, x in history_calls if "days" not in (x["arguments"] or {})]
    out.append(f"- The agent called get_session_history {len(history_calls)} times. {len(no_days)} of those left out 'days', so the server used its default of 7 days. The notebook's last session was 9 days ago. This is recorded, not fixed.")
    out.append("- The server accepts unknown arguments without an error (checked with get_mistakes). Recorded, not fixed.")
    out.append("")
    (HERE / f"results{suffix}.md").write_text("\n".join(out), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--runs", default=str(RUNS), help="folder of run files")
    parser.add_argument("--suffix", default="", help="added to output file names, e.g. -small4")
    parser.add_argument("--before", default=str(BEFORE_FIX), help="folder of earlier agent runs, or 'none'")
    args = parser.parse_args()

    runs = load_runs(Path(args.runs))
    before = [] if args.before == "none" else [r for r in load_runs(Path(args.before)) if r["planner"] == "agent"]
    models = sorted({r.get("model", "unknown") for r in runs})
    expected = len(REQUESTS) * 2 * 3
    print(f"Loaded {len(runs)} run files (expected {expected}), model(s): {', '.join(models)}.")
    write_scoring(runs, args.suffix)
    write_results(runs, before, args.suffix, ", ".join(models))
    print(f"Wrote scoring{args.suffix}.md, scoring-key{args.suffix}.md and results{args.suffix}.md in planner/.")


if __name__ == "__main__":
    main()
