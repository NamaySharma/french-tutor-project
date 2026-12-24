# CLAUDE.md: French tutor

For Claude Code, which **builds** this project. How the tutor teaches will go in `tutor/` (Part 3), not here.

## What this is
A personal French tutor, A1 to A2 for now. It is also my project for learning how AI systems are built. I direct and check the work. I don't write code, so explain things in simple words.

## Where things are
| I need… | Go to |
|---|---|
| What we are building and the scope | `docs/prd.md` |
| Why we chose something | `docs/decisions/` |
| What I must learn, and the mastery rule | `syllabus/a1-a2/syllabus.md` |
| The MCP server: tools, rules, data formats, tests | `mcp-server/SPEC.md` |
| What happened last time | the latest file in `logs/` |

Open only what the task needs.

## Folders
```
french-tutor-project/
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
└── logs/                     YYYY-MM-DD.md, build notes only
```
Added later, only when needed: `tutor/` (Part 3), `evals/` (Part 6).

My real learning data is in `french-tutor-data/`, a separate folder on my computer, outside this project. Never open, read or change it, even if you can. Use `mcp-server/sample-data/`.

## Folder rules
- One folder, one job. If a new file doesn't clearly fit, ask me
- Each fact lives in one place. Point to it, don't copy it
- No new top-level folder without asking
- No empty folders for later

## Working rules
- **Explain before building.** Show the plan, what could go wrong, and options when there is a real choice. Wait for my yes
- **One thing at a time.** No extra features, refactoring or clean-up unless I ask
- **Never put real learner data in this project**, including in logs, tests and examples
- **Never edit the syllabus or the PRD.** Suggest changes to me
- **Say what you didn't test**, and what you're not sure about

## Each session
- **Start:** read this file and the latest log
- **End:** write `logs/YYYY-MM-DD.md`: what was built, what was tested, what is next, open questions

## Status
Part 1: MCP server, done. Part 2: session planner, done (decision 003). Next: Part 3.