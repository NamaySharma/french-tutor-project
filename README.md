# French tutor

A personal French tutor for one learner, from A1 to A2. It explains, gives exercises, holds conversations, corrects, and remembers mistakes from one session to the next.

It is also a learning project: how to build an AI system, test it, and write down why each choice was made. The owner directs and checks. Claude Code writes the code.

## How it works
| Part | What it does | AI? |
|---|---|---|
| **Tutor** (`tutor/`) | Claude Code with its own rules, five skills and limited permissions. Runs on Claude Haiku 5.5 | Yes |
| **Notebook server** (`mcp-server/`) | Saves levels, mistakes, phrases and sessions. Decides when a topic is mastered and what to review | No |
| **Syllabus** (`syllabus/`) | The fixed list of 107 topics | No |
| **FSI material** (`tutor/materials/`) | An index from syllabus topics to pages and audio of the FSI French Basic Course | No |
| **Session planner** (`planner/`) | An experiment on planning a session. Not connected to the tutor | Yes |
| **Tests** (`evals/`) | Runs the tutor on an invented learner and keeps the raw answers | Tests the AI |

The main idea: **the AI judges the French, plain code keeps the score.** The tutor can't mark a topic as mastered, can't delete anything, and must ask before saving a level.

## What we know so far
Full results, including what went wrong: [`evals/results.md`](evals/results.md).

- **15 tests, 3 runs each:** 34 of 45 at first, 44 of 45 after one added rule
- **The skills make the tutor save mistakes.** They did not clearly make its corrections better
- **Loading a whole unit beat searching it:** 15 of 15 against 9 of 15
- **A separate examiner was not better:** 35 of 36 each, for twice the cost
- **It can still be wrong.** In one run it called a wrong sentence correct

The tests are small, use an invented learner, and were scored by Claude Code. Nobody has measured whether the tutor improves anyone's French.

## Try it
Tested on Windows 11 only. You need [Claude Code](https://code.claude.com/docs) with an account, and Python (built with 3.13).

1. Install the server, from `mcp-server/`:
   ```
   python -m venv .venv
   .venv\Scripts\pip install -r requirements.txt
   ```
2. Make a notebook folder outside this project. An empty folder is enough. To try it with an invented learner, copy `planner/fake_learner/` there
3. Tell the tutor where it is, then open a new terminal:
   ```
   setx FRENCH_TUTOR_TEST_DATA "<your notebook folder>"
   ```
4. Start the tutor from its own folder:
   ```
   cd tutor
   claude
   ```
   The first time, Claude Code asks if you trust the folder and its `french-tutor` server
5. Say hello, or ask a question about French

The FSI book and audio are not in this repo. The index and file list show what goes in `tutor/materials/fsi/`.

To run the tests again: `python evals/run.py tests <new name>` from the main folder. This uses your Claude account.

## Where to read more
- What it should do: [`docs/prd.md`](docs/prd.md)
- Why each choice was made: [`docs/decisions/`](docs/decisions/)
- The server's rules: [`mcp-server/SPEC.md`](mcp-server/SPEC.md)
- What happened each day: [`logs/`](logs/)

## Next steps
None of these is built.

1. **Other FSI units.** Only Unit 1 of 24 is transcribed and indexed
2. **Planner fixes.** The three listed in [`docs/decisions/003-session-planner.md`](docs/decisions/003-session-planner.md)
3. **Handover document**
4. **A2A** (agents talking to other agents)
