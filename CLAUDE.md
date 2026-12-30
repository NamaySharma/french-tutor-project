# CLAUDE.md: French tutor

For Claude Code, which **builds** this project. How the tutor teaches is in `tutor/`, not here.

## What this is
A personal French tutor, A1 to A2 for now. It is also my project for learning how AI systems are built. I direct and check the work. I don't write code, so explain things in simple words.

The tutor is **one agent**. It runs in Claude Code, opened in `tutor/`, with its skills in `tutor/.claude/skills/` and the MCP server in `mcp-server/`.

## Where things are
| I need… | Go to |
|---|---|
| What we are building and the scope | `docs/prd.md` |
| Why we chose something | `docs/decisions/` |
| What I must learn, and the mastery rule | `syllabus/a1-a2/syllabus.md` |
| The MCP server: tools, rules, data formats, tests | `mcp-server/SPEC.md` |
| The session planner | `planner/` |
| The tutor's always-on rules | `tutor/CLAUDE.md` |
| How the tutor does each job | `tutor/.claude/skills/` |
| Which FSI exercise fits which topic | `tutor/materials/fsi-index.md` |
| The invented school agent and the bridge to it | `school-agent/` |
| How well the tutor does, and the tests | `evals/results.md` |
| Where we are, and what happened last time | the latest file in `logs/` |

Open only what the task needs.

## Folders
```
agentic-architecture-portfolio/
├── CLAUDE.md
├── README.md
├── docs/
│   ├── prd.md
│   └── decisions/            one file per decision: question, options, choice, why
├── syllabus/
│   └── a1-a2/syllabus.md     read-only
├── mcp-server/
│   ├── SPEC.md
│   ├── src/
│   ├── tests/
│   └── sample-data/          a fake learner
├── planner/                  decides what today's session covers
├── tutor/                    the tutor's own folder; Claude Code opens here
│   ├── CLAUDE.md             always-on rules
│   ├── .claude/
│   │   ├── settings.json     the tutor's model, permissions and MCP rules
│   │   ├── agents/           french-examiner, used only when I ask
│   │   └── skills/           one folder per job, each with a SKILL.md
│   │       ├── french-explain/
│   │       ├── french-practise/
│   │       ├── french-conversation/
│   │       ├── french-correct/
│   │       └── french-level-check/
│   ├── .mcp.json             the tutor's MCP servers: the notebook, and the bridge to the school
│   └── materials/
│       ├── fsi-index.md      syllabus topic → FSI unit, page, audio
│       ├── fsi-files.md      names and sizes of my FSI files
│       └── fsi/              my FSI PDFs, audio and unit texts, never in Git
├── school-agent/             an invented language school's own agent (A2A)
│   ├── agent.py              the school's program, on Mistral Small
│   ├── bridge.py             MCP server with one tool, ask_school. On the tutor's side
│   └── class_data.json       invented classes and homework
├── evals/                    tests of the tutor
│   ├── cases.json            tests and expected results, written before running
│   ├── run.py                runs them on an invented learner
│   ├── results.md
│   └── raw/                  raw answers, never overwritten
└── logs/                     YYYY-MM-DD.md, build notes only
```

My real learning data is in `french-tutor-data/`, a separate folder on my computer, outside this project. You don't have access to it and don't need it. Use the fake learners: `mcp-server/sample-data/` for the server, `planner/fake_learner/` for the planner.

## Folder rules
- One folder, one job. If a new file doesn't clearly fit, ask me
- Each fact lives in one place. Point to it, don't copy it
- No new top-level folder without asking
- No empty folders for later

## Tutor files
- Files in `tutor/` are instructions for the tutor, **not for you**. Edit them when I ask, but don't follow them
- The tutor's skills live only in `tutor/.claude/skills/`. They may load when you edit there. Never follow them
- The tutor runs in Claude Code, opened in `tutor/`. Nothing is uploaded: the files in `tutor/` are what it uses

## Working rules
- **Explain before building.** Show the plan, what could go wrong, and options when there is a real choice. Wait for my yes
- **One thing at a time.** No extra features, refactoring or clean-up unless I ask
- **Never put real learner data in this project**, including in logs, tests and examples
- **Never commit API keys.** They stay in `.env`, which Git ignores
- **Never edit the syllabus or the PRD.** Suggest changes to me
- **Say what you didn't test**, and what you're not sure about

## Each session
- **Start:** read this file and the latest log
- **End:** write `logs/YYYY-MM-DD.md`: what was built, what was tested, what is next, open questions