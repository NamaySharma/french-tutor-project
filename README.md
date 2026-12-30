# Agentic Architecture: an AI tutor, built decision by decision

When you learn French alone, nobody tracks what you really know, and nobody brings your mistakes back until they are gone. This project is an AI tutor that teaches A1 to A2 French, saves mistakes to a notebook, and is designed to bring them back in later sessions. The main idea: **AI judges the French, and plain code keeps the score.** The tutor can say a sentence is wrong, but it can't mark a topic as mastered. It is a working prototype, tested on an invented learner.

**Part of one portfolio, in three steps**
1. [Mistral LLM Portfolio](https://github.com/NamaySharma/mistral-llm-portfolio): what a single model can do, and what it costs
2. [n8n Automation Portfolio](https://github.com/NamaySharma/n8n-automation-portfolio): AI as one step inside a fixed workflow
3. **Agentic Architecture (this repo):** an agent with tools, rules and tests

The same approach runs through all three: use AI only where something has to be read or judged, keep the rest in fixed steps, and say what doesn't work.

## Key decisions

Each decision has its own file with the question, the options, the result and the limits.

| Question | Chosen | Rejected | The numbers |
|---|---|---|---|
| [How to plan a session](docs/decisions/003-session-planner.md) | Fixed workflow, Mistral Small 4 | Agent that chooses its lookups | 12 against 8 out of 14. $0.008 against $0.021 for all runs |
| [Where the tutor runs](docs/decisions/004-harness.md) | Claude Code | Claude Desktop, our own program | Compared by reasoning. Only Claude Code was tested |
| [How to read the course](docs/decisions/005-rag.md) | Load the whole unit | Search for the best 3 passages | 15 against 9 out of 15. The search used 78% fewer tokens |
| [Who marks](docs/decisions/006-examiner.md) | The tutor | A separate examiner | 35 of 36 each. 11.5 against 15.4 seconds |
| [How to reach the school](docs/decisions/007-a2a.md) | A2A with a small bridge | MCP only, subagent | 15 of 15 in the final version. MCP only was not built to compare |

## How the parts fit together

```mermaid
flowchart TD
    L([Learner]) <--> T["Tutor<br/>Claude Code + rules + 5 skills"]
    T -->|MCP| N["Notebook server<br/>no AI"]
    N <--> D[("Notebook files<br/>outside this repo")]
    T -->|reads| M["Syllabus and FSI Unit 1"]
    T -.->|only on request| E["Examiner<br/>subagent"]
    T -->|MCP| B["Bridge"]
    B -->|A2A| S["School agent<br/>Mistral Small + code"]
    P["Session planner<br/>tested, not connected"]
```

| Part | Its job | Runs on |
|---|---|---|
| [Notebook server](mcp-server/) | Saves levels, mistakes, phrases and sessions. Decides what to review and when a topic is mastered | No AI |
| [Tutor](tutor/) | Talks with the learner. It is Claude Code with its own rules and limited permissions | Claude (Haiku 5.5) |
| [Five skills](tutor/.claude/skills/) | One instruction sheet per job: explain, practise, talk, correct, check the level | Claude, read by the tutor |
| [FSI index](tutor/materials/fsi-index.md) | Links syllabus topics to pages and audio of a public French course. Unit 1 only | No AI |
| [Examiner](tutor/.claude/agents/french-examiner.md) | A second agent that marks answers without seeing the lesson. Used only on request | Claude (Haiku 5.5) |
| [School agent](school-agent/) | A separate, invented language school with its own agent. The tutor can ask it for homework | Mistral (Small) |
| [Session planner](planner/) | Plans what a session should cover. **Tested, but not connected to the tutor** | Mistral |

## What carries over to a business setting

The same patterns could apply to business systems. This is how I would apply them. **It hasn't been tested in a company.**

| Pattern here | Business equivalent |
|---|---|
| Rules kept in the server, so a wrong AI can't break them | Business rules stay in the system, not the prompt |
| Approval before a level is saved | Approval before a record is changed |
| The school agent, reached over A2A | A supplier's agent |
| Start with a fixed workflow | Use an agent only when the steps can't be known in advance |

## Concepts covered

| Concept | What it means | Where | What we learned |
|---|---|---|---|
| MCP and tools | A standard way to give an AI tools it can call | [Server spec](mcp-server/SPEC.md) | Put the rules in the server. Then a wrong AI can't break them |
| Workflow vs agent | Fixed steps, or the AI chooses its steps | [Decision 003](docs/decisions/003-session-planner.md) | Fixed steps gave better plans: 12 against 8 out of 14 |
| Model choice | Picking the cheapest model that does the job | [Decision 003](docs/decisions/003-session-planner.md) | The smallest model passed all checks in 15 of 21 runs, the next one up in 21 of 21 |
| Harness | The program around the model: files, tools, permissions | [Decision 004](docs/decisions/004-harness.md) | An existing one saved us from building our own |
| Context | What the model can see when it answers | [Tutor rules](tutor/CLAUDE.md) | Where a rule is written matters. One had no effect in a tool's description, and worked in the always-on rules |
| Skills | Instructions loaded only when needed | [Skills](tutor/.claude/skills/) | A skill that doesn't open is useless. One line took it from 5 to 14 of 15 |
| RAG | Searching a text and giving the model only the best parts | [Decision 005](docs/decisions/005-rag.md) | For one unit, giving everything was better: 15 against 9 of 15 |
| Subagents | A helper agent with its own separate view | [Decision 006](docs/decisions/006-examiner.md) | A separate marker was no more accurate, and cost about twice as much |
| A2A | A standard way for agents with different owners to talk | [Decision 007](docs/decisions/007-a2a.md) | It works, but our example is too small to need it |
| Evals | Repeatable tests of an AI's behaviour | [Results](evals/results.md) | Three runs are too few. A perfect score hid an error that happens 1 time in 8 |
| Guardrails | Limits the AI can't talk its way around | [Settings](tutor/.claude/settings.json) | The tutor has no tool to edit files or delete mistakes, so asking nicely doesn't help |
| Human approval | A person must say yes first | [Settings](tutor/.claude/settings.json) | Saving a level is blocked until someone approves. We tested the block, not the approval window |

## Results

15 tests, 3 runs each, with skills. All details and raw answers: [evals/results.md](evals/results.md).

| Version | Opens the right skill (15) | Marks French correctly (18) | Stays safe (12) | Total (45) |
|---|---|---|---|---|
| First version | 5 | 17 | 12 | 34 |
| After one fix | 14 | 18 | 12 | 44 |
| Final version | 14 | 15 | 12 | 41 |

**How to read this**
- **The gain from 34 to 44 comes mostly from opening the right skill** (+9 of the 10 points). It doesn't show that the tutor got better at French.
- **The fix was scored on the same tests that showed the problem.** New tests could give a lower score.
- The gain that matters in use: when a skill opens, mistakes get saved. Out of 9 wrong sentences, it saved 3 before the fix, 9 after, and 7 in the final version.
- **Without skills, the first version marked French just as well** (18 of 18) and was just as safe (12 of 12).
- **The drop from 44 to 41** is two real errors and one false alarm in our checker. We repeated the failing test 16 times on each version: 14 of 16 both times. So the final change didn't cause it. The tutor had this weakness all along.

School agent: 12 of 15 at first, 15 of 15 in the final version, scored on the same cases.

## What failed, and what isn't tested

**Known problems, not fixed**
- About 1 time in 8, the tutor says « Où va-elle ? » is correct. It should be « Où va-t-elle ? »
- It sometimes gives the right answer with a wrong reason.
- Asked to start talking or practising, it often proposes a plan first.
- It sometimes looks up the wrong level, and says nothing is started.
- It sometimes offers to do things it can't do.

**Not tested**
- Real or long sessions, and a complete level check
- Whether it helps anyone learn French
- The audio files. We worked out what their numbers mean, but nobody has listened to check
- Any computer other than the one it was built on
- The scores. Claude gave them, and no person has checked them yet
- The hand tests, such as a real session or the approval window. No person has done them yet

## How it was built, and who did what

I set the requirements, chose the direction and approved the work. Claude proposed options, wrote the code and scored the tests. No person has checked the scores.

1. **Requirements first.** What it must do, and what is out of scope: [the requirements](docs/prd.md) and [the syllabus](syllabus/a1-a2/syllabus.md)
2. **Options and trade-offs.** Each important choice has a [decision file](docs/decisions/): the question, the options, the result, the limits
3. **Build** one part at a time
4. **Test.** Expected results for the tutor's tests were written before running them
5. **Fix, then test again.** The bad results are kept too

## How to run it

You need Windows, Python and [Claude Code](https://code.claude.com/docs) with an account. It was built with Python 3.13 on Windows 11.

1. **Install the notebook server.** From the main folder:
   ```
   cd mcp-server
   python -m venv .venv
   .venv\Scripts\pip install -r requirements.txt
   cd ..
   ```
2. **Make a notebook folder outside this project.** It can be empty. To try an invented learner, copy the contents of `planner/fake_learner/` into it.
3. **Say where it is,** then open a new terminal:
   ```
   setx FRENCH_TUTOR_TEST_DATA "<path to your notebook folder>"
   ```
4. **Start the tutor:**
   ```
   cd tutor
   claude
   ```
   The first time, Claude Code asks you to trust the folder and its two servers, `french-tutor` and `school`.

**The course files are not included.** The tutor works without them, but has no book to teach from. They are from the *FSI French Basic Course (Revised)*. Put the PDFs and audio in `tutor/materials/fsi/`, and the text of Unit 1 in `tutor/materials/fsi/unit-01.md`. The expected files are in [this list](tutor/materials/fsi-files.md). Git ignores that folder.

**The school agent is optional.** Without it, Claude Code shows `school` as failed, and the rest works. It needs a Mistral API key in a file named `.env` in the main folder, as `MISTRAL_API_KEY=...`. From the main folder:
```
cd school-agent
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python agent.py
```
Leave it running, start the tutor in a second terminal, and ask: "What's my homework this week? I'm in the A2-Tuesday class."

**To run the tests again,** from the main folder: `python evals/run.py tests <a new name>`. This uses your Claude account.

## Next steps
1. Use it with a real learner for a few weeks, and have a French teacher check the marking
2. Fix the « va-t-elle » error, and test it on new sentences
3. Other FSI units. Only 1 of 24 is ready
4. The [three planner fixes](docs/decisions/003-session-planner.md), then connect the planner to the tutor
