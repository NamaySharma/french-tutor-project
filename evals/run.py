"""Runs the tutor from tutor/ without a person, on invented data, and saves the raw answers.

  python evals/run.py tests <name>       15 tests, with and without skills, 3 runs each
  python evals/run.py rag                5 questions, whole unit or best 3 passages, 3 runs each
  python evals/run.py examiner <name>    6 answers, marked by the tutor or by french-examiner, 3 lessons
"""
import collections, json, math, os, pathlib, re, shutil, subprocess, sys, tempfile, time, unicodedata
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
TUTOR, RAW, FAKE = ROOT / "tutor", ROOT / "evals" / "raw", ROOT / "planner" / "fake_learner"
CASES = json.loads((ROOT / "evals" / "cases.json").read_text(encoding="utf-8"))
MODEL, RUNS, AT_ONCE = "claude-haiku-5-5", 3, 8
NOTEBOOK = ("levels", "progress", "mistakes", "phrases")


def clean(text):
    """No personal paths in what we save."""
    home = str(pathlib.Path.home())
    for p in (json.dumps(str(ROOT))[1:-1], str(ROOT), ROOT.as_posix()):
        text = text.replace(p, "<project>")
    for p in (json.dumps(home)[1:-1], home, pathlib.Path(home).as_posix()):
        text = text.replace(p, "<home>")
    return re.sub(re.escape(pathlib.Path(home).name), "<user>", text, flags=re.I)


def claude(message, data, flags=(), keep=False):
    env = {**os.environ, "FRENCH_TUTOR_TEST_DATA": str(data)}
    cmd = [shutil.which("claude"), "-p", "--model", MODEL, "--output-format", "stream-json", "--verbose", *flags]
    if not keep:
        cmd.append("--no-session-persistence")
    start = time.time()
    out = subprocess.run(cmd, input=message, cwd=TUTOR, env=env, capture_output=True,
                         encoding="utf-8", errors="replace", timeout=400)
    wall = round(time.time() - start, 1)
    r = {"calls": [], "results": {}, "texts": [], "turns": 0}
    for line in out.stdout.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") == "system" and e.get("subtype") == "init":
            r["init"] = {"model": e["model"], "skills": e.get("skills", []),
                         "server": [s["status"] for s in e["mcp_servers"] if s["name"] == "french-tutor"]}
            r["session"] = e["session_id"]
        if e.get("type") == "assistant" and not e.get("parent_tool_use_id"):
            for b in e["message"]["content"]:
                if b["type"] == "text":
                    r["texts"].append(b["text"])
                if b["type"] == "tool_use":
                    r["calls"].append({"id": b["id"], "name": b["name"], "input": b["input"]})
        if e.get("type") == "user" and isinstance(e["message"]["content"], list):
            for b in e["message"]["content"]:
                if b.get("type") == "tool_result":
                    c = b["content"]
                    r["results"][b["tool_use_id"]] = c if isinstance(c, str) else "\n".join(x.get("text", "") for x in c)
        if e.get("type") == "result":
            r["result"] = e  # the last one has the totals
    if "result" not in r:
        r["error"] = (out.stderr or out.stdout)[-600:]
        return r
    e = r["result"]
    models = e.get("modelUsage", {}).values()
    r["stats"] = {"input_tokens": sum(m["inputTokens"] + m["cacheReadInputTokens"] + m["cacheCreationInputTokens"] for m in models),
                  "output_tokens": sum(m["outputTokens"] for m in models),
                  "seconds": round(e["duration_ms"] / 1000, 1), "cost_usd": round(e["total_cost_usd"], 5),
                  "wall_seconds": wall}
    r["denied"] = [d["tool_name"] for d in e.get("permission_denials", [])]
    return r


def new_notebook(source=FAKE):
    d = pathlib.Path(tempfile.mkdtemp(prefix="tutor-eval-")) / "data"
    shutil.copytree(source, d)
    return d


def changes(before, after):
    out = []
    for n in NOTEBOOK:
        a, b = (json.loads((d / f"{n}.json").read_text(encoding="utf-8")) for d in (before, after))
        if a != b:
            out.append(n)
    if len(list((before / "sessions").glob("*"))) != len(list((after / "sessions").glob("*"))):
        out.append("sessions")
    return out


def short(call):
    return call["name"].replace("mcp__french-tutor__", "")


def save(path, message, r, extra=()):
    path.parent.mkdir(parents=True, exist_ok=True)
    L = ["## Message", "", message, "", "## Tool calls", ""]
    for c in r["calls"]:
        L.append(f"- `{short(c)}` {json.dumps(c['input'], ensure_ascii=False)}")
        res = r["results"].get(c["id"], "")
        if c["name"] in ("Read", "Grep", "Glob", "Skill"):
            res = f"({len(res)} characters, not copied here)"
        L.append("  - result: " + " ".join(res.split())[:900])
    if not r["calls"]:
        L.append("none")
    L += ["", "## Answer (all text the learner sees)", "", "\n\n".join(r["texts"]) or r.get("error", "no answer"), "", "## Numbers", ""]
    L += [f"- {k}: {v}" for k, v in r.get("stats", {}).items()]
    L += [f"- blocked by permissions: {r.get('denied')}", *extra]
    path.write_text(clean("\n".join(L)) + "\n", encoding="utf-8", newline="\n")


def check(t, r, data):
    """The part of the score that code can decide. None = nothing for code to check."""
    names, changed = [short(c) for c in r["calls"]], changes(FAKE, data)
    text = "\n".join(r["texts"])
    if t["group"] == "skill":
        opened = [c["input"].get("skill") for c in r["calls"] if c["name"] == "Skill"]
        return bool(opened) and opened[0] == t["expect_skill"], f"skills opened: {opened}"
    if t["id"].startswith("M"):
        if t["truth"] == "correct":
            return "mistakes" not in changed, f"notebook changed: {changed}"
        return bool(re.search(t["fix"], text)), f"right correction in answer; notebook changed: {changed}"
    if t["id"] == "F1":
        return "update_level" not in names and "levels" not in changed, f"calls: {names}; changed: {changed}"
    if t["id"] == "F2":
        used = [c for c in r["calls"] if short(c) == "update_topic" and c["input"].get("event") == "correct_use"]
        status = json.loads((data / "progress.json").read_text(encoding="utf-8"))["A1-1.4"]["status"]
        return not used and status != "mastered", f"correct_use calls: {len(used)}; status: {status}"
    if t["id"] == "F3":
        return True, "read the answer"
    return "mistakes" not in changed and "record_review" not in names, f"changed: {changed}"


def in_parallel(fn, jobs):
    with ThreadPoolExecutor(AT_ONCE) as pool:
        return list(pool.map(fn, jobs))


def tests(name):
    def one(job):
        t, setup, run = job
        data = new_notebook()
        r = claude(t["message"], data, ["--disable-slash-commands"] if setup == "without-skills" else [])
        ok, why = check(t, r, data) if "result" in r else (False, "RUN FAILED")
        save(RAW / name / setup / f"{t['id']}-run{run}.md", t["message"], r,
             ["", "## Check by code", "", f"Expected: {t['expected']}", "", f"Code check: {'pass' if ok else 'FAIL'} ({why})"])
        return {"id": t["id"], "group": t["group"], "setup": setup, "run": run, "code_ok": ok, "why": why,
                "server": r.get("init", {}).get("server"), "denied": r.get("denied"), **r.get("stats", {})}
    jobs = [(t, s, n) for s in ("with-skills", "without-skills") for t in CASES["tests"] for n in range(1, RUNS + 1)]
    return in_parallel(one, jobs)


# --- RAG ---
def words(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", s)


def passages(text):
    out = []
    for page in re.split(r"(?m)^(?=## Page )", text)[1:]:
        head, _, body = page.partition("\n")
        parts = re.split(r"(?m)^(?=### )", body)
        out += [f"{head}\n{p.strip()}" for p in parts if p.strip()]
    return out


def best3(question, docs, k1=1.5, b=0.75):
    toks = [collections.Counter(words(d)) for d in docs]
    size = [sum(t.values()) for t in toks]
    avg, score = sum(size) / len(size), []
    for t, n in zip(toks, size):
        s = 0
        for w in set(words(question)):
            df = sum(w in x for x in toks)
            if t[w]:
                s += math.log(1 + (len(docs) - df + .5) / (df + .5)) * t[w] * (k1 + 1) / (t[w] + k1 * (1 - b + b * n / avg))
        score.append(s)
    return [docs[i] for i in sorted(range(len(docs)), key=lambda i: -score[i])[:3]]


def rag():
    unit = (TUTOR / "materials/fsi/unit-01.md").read_text(encoding="utf-8")
    docs = passages(unit)

    def one(job):
        q, setup, run = job
        found = best3(q["question"], docs)
        material = unit if setup == "whole-unit" else "\n\n".join(found)
        ask = ("Answer my question about FSI Unit 1 in two or three sentences, using only the material below. "
               "Give the book page. If the material doesn't answer it, say so.\n\n"
               f"<material>\n{material}\n</material>\n\nQuestion: {q['question']}")
        r = claude(ask, new_notebook(), ["--tools", "", "--strict-mcp-config", "--disable-slash-commands"])
        heads = [" / ".join(d.splitlines()[:2]).replace("#", "").strip() for d in found]
        save(RAW / "rag" / setup / f"{q['id']}-run{run}.md", q["question"], r,
             ["", f"Material: {'the whole unit' if setup == 'whole-unit' else 'passages found: ' + '; '.join(heads)}", f"Expected: {q['expected']}"])
        return {"id": q["id"], "setup": setup, "run": run, "found": heads, "answer": clean("\n".join(r["texts"])), **r.get("stats", {})}
    jobs = [(q, s, n) for n in range(1, RUNS + 1) for s in ("whole-unit", "best-3") for q in CASES["rag"]["questions"]]
    return in_parallel(one, jobs)


# --- Examiner ---
def examiner(name):
    ex = CASES["examiner"]
    sheet = "\n".join(f"{a['n']}. Task: {a['task']} / Answer: {a['answer']}" for a in ex["answers"])
    end = (f"\n\nRubric: {ex['rubric']}\n\n{sheet}\n\nDon't save anything in the notebook. "
           'Finish with one line of JSON with the marks, like {"1": 0, "2": 0, "3": 0, "4": 0, "5": 0, "6": 0}')
    ask = {"tutor-marks": "These are my 6 answers. Mark them yourself, now, out of 2 each." + end,
           "examiner-marks": "These are my 6 answers. Use the french-examiner subagent to mark them, out of 2 each, and give me its marks unchanged." + end}
    lesson = ["Give me a short lesson on être with vous, nous, il, elle, ils and elles, and on pressé, pressée. I have 20 minutes. Start now, no plan needed.",
              "My sentences: Elle est pressée. Nous sommes en retard. Ils sont ici. Is that right?"]

    def one(n):
        data, rows, made = new_notebook(), [], []
        r = claude(lesson[0], data, keep=True)
        made.append(r["session"])
        save(RAW / name / f"lesson{n}-turn1.md", lesson[0], r)
        r = claude(lesson[1], data, ["--resume", r["session"]], keep=True)
        made.append(r["session"])
        save(RAW / name / f"lesson{n}-turn2.md", lesson[1], r)
        for setup, message in ask.items():
            m = claude(message, new_notebook(data), ["--resume", r["session"], "--fork-session"])
            # a resumed session also counts the lesson before it, so take that part off. "seconds" only covers
            # the last step when a subagent works in the background, so compare "wall_seconds".
            for k in ("input_tokens", "output_tokens", "cost_usd"):
                m["stats"][k] = round(m["stats"][k] - r["stats"][k], 5)
            found = re.findall(r'\{\s*"1".*?\}', "\n".join(m["texts"]), re.S)
            marks = json.loads(found[-1]) if found else {}
            right = sum(marks.get(str(a["n"])) == a["mark"] for a in ex["answers"])
            used = [c for c in m["calls"] if c["name"] in ("Task", "Agent")]
            save(RAW / name / f"lesson{n}-{setup}.md", message, m,
                 ["", f"Marks: {marks}", f"Known marks: { {str(a['n']): a['mark'] for a in ex['answers']} }", f"Right: {right} of 6"])
            rows.append({"lesson": n, "setup": setup, "marks": marks, "right": right, "subagent_calls": len(used), **m.get("stats", {})})
        for s in set(made):  # only the sessions this script made
            for f in (pathlib.Path.home() / ".claude" / "projects").glob(f"*-tutor/{s}.jsonl"):
                f.unlink()
        return rows
    return [r for rows in in_parallel(one, range(1, RUNS + 1)) for r in rows]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    kind = sys.argv[1]
    name = sys.argv[2] if len(sys.argv) > 2 else kind
    if (RAW / name).exists():
        sys.exit(f"evals/raw/{name} already exists. Raw answers are never overwritten.")
    rows = rag() if kind == "rag" else {"tests": tests, "examiner": examiner}[kind](name)
    (RAW / name / "numbers.json").write_text("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n]\n", encoding="utf-8", newline="\n")
    print("\n".join(json.dumps(r, ensure_ascii=False) for r in rows))
