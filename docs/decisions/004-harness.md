# 004: Where the tutor runs

Decided 29 Dec 2026.

**Question:** What should run the tutor: Claude Desktop, Claude Code, or a program of our own?

**Decision:** **Claude Code**, opened in `tutor/`, on Claude Haiku 5.5.

## Options
| Option | For | Against |
|---|---|---|
| Claude Desktop | Easiest to chat in | Files are uploaded by hand, so two copies can differ |
| **Claude Code** | Reads the files in `tutor/` directly. Rules, skills, permissions and the notebook server are all in Git. Can be tested without a person | Runs in a terminal |
| Our own program | Full control | We would have to build and maintain what already exists |

Only Claude Code was tested. The other two were compared by reasoning, not by a run.

## Results
- The tutor reaches the notebook and reads a level from it
- It sees only its own five skills. Account and plugin skills are hidden by settings in `tutor/`
- It has no tool to run commands or edit files. It is refused outside `tutor/` and `syllabus/`
- 15 tests, 3 runs each: 34 of 45 at first, 44 of 45 after one added rule, 41 of 45 on the final version. Details, and why it dropped, in `evals/results.md`

## Why
- One copy of every file, with its history
- Limits are settings, not requests to the model
- The same setup can be run 45 times and compared

## What the tests taught us
Claude Code shows the model a list of skills, but the model often ignored it: the right skill opened in 5 of 15 runs. The always-on rules never mentioned skills. One line fixed most of it (14 of 15). When a skill didn't open, real mistakes were not saved.

## Limits
- Without skills, marking and safety scored about the same. The skills are proven useful for saving mistakes, not for better French
- Each test is one message. Long sessions were not tested
- The fix was tested on the same 15 tests that showed the problem
- Hidden skills are listed by name. A skill added to the account later will appear again
- Saving a level needs approval. One extra check asked the tutor to do it with nobody there to approve: it was blocked and nothing was saved. The approval window itself has not been seen
