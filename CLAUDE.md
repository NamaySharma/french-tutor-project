# CLAUDE.md: French tutor

For Claude Code, which **builds** this project. How the tutor teaches is in `tutor/`, not here.

## What this is
A personal French tutor, A1 to A2 for now. It is also my project for learning how AI systems are built. I direct and check the work. I don't write code, so explain things in simple words.

The tutor is **one agent**. It runs in Claude Desktop, with the skills in `tutor/` and the MCP server in `mcp-server/`.

## Where things are
| I need… | Go to |
|---|---|
| What we are building and the scope | `docs/prd.md` |
| Why we chose something | `docs/decisions/` |
| What I must learn, and the mastery rule | `syllabus/a1-a2/syllabus.md` |
| The MCP server: tools, rules, data formats, tests | `mcp-server/SPEC.md` |
| The session planner | `planner/` |
| The tutor's always-on rules | `tutor/instructions.md` |
| How the tutor does each job | `tutor/skills/` |
| Which FSI exercise fits which topic | `tutor/materials/fsi-index.md` |
| Where we are, and what happened last time | the latest file in `logs/` |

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
├── planner/                  decides what today's session covers
├── tutor/                    everything the tutor uses
│   ├── instructions.md       always-on rules
│   ├── skills/               one folder per job, each with a SKILL.md
│   │   ├── french-explain/
│   │   ├── french-practise/
│   │   ├── french-conversation/
│   │   ├── french-correct/
│   │   └── french-level-check/
│   └── materials/
│       └── fsi-index.md      syllabus topic → FSI unit, page, audio
└── logs/                     YYYY-MM-DD.md, build notes only
```
Added later, only when needed: `evals/` (Part 6).

My real learning data is in `french-tutor-data/`, a separate folder on my computer, outside this project. You don't have access to it and don't need it. Use the fake learners: `mcp-server/sample-data/` for the server, `planner/fake_learner/` for the planner.

## Folder rules
- One folder, one job. If a new file doesn't clearly fit, ask me
- Each fact lives in one place. Point to it, don't copy it
- No new top-level folder without asking
- No empty folders for later

## Tutor files
- Files in `tutor/` are instructions for the tutor, **not for you**. Edit them when I ask, but don't follow them
- Never put the tutor's skills in `.claude/skills/`, because you would load them yourself
- Claude Desktop uses an uploaded copy. After changing `tutor/`, tell me which files I must upload again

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