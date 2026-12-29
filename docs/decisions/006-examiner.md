# 006: A separate examiner

Decided 29 Dec 2026.

**Question:** Should a separate subagent mark my answers without seeing the lesson, or can the tutor mark its own lesson?

**Decision:** **The tutor marks.** `french-examiner` stays available, but only when I ask for it. No skill uses it.

## Options
| Option | Idea |
|---|---|
| **The tutor marks** | It has the lesson in view. The risk: being kind because it taught it |
| `french-examiner` marks | It gets only tasks, answers and rubric. The risk: more cost and time |

## Results
6 answers with known marks, after a real lesson, 6 lessons in all. Details in `evals/results.md`.

| | Marks right (36) | Tokens in | Seconds | Cost |
|---|---|---|---|---|
| The tutor | 35 | 27,897 | 11.5 | $0.0013 |
| `french-examiner` | 35 | 89,913 | 15.4 | $0.0028 |

Tokens, time and cost are averages from the second round of 3 lessons. The first round measured them wrongly.

## Why
- Same accuracy, and the same single error
- The examiner costs about twice as much, uses three times the tokens and takes a third longer
- We found no sign that the tutor is kinder to its own lesson

## Limits
- Six short answers about *être*, with a clear rubric. This is too easy to separate the two. A free text or a full level check could give another result
- The lessons were two messages long. A bias could grow in a long lesson
- Both use the same model, so they can share the same blind spots
- The known marks were written by Claude Code. No teacher checked them

## Look at this again
When the level check is used for real, compare the two on a piece of free writing marked by a teacher.
