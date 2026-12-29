---
name: french-level-check
description: Tests my French level in one skill, in DELF format. Use only when I ask for a level check, a mock exam or to know my level. Not for daily practice.
---
## Goal
An honest estimate for one skill (listening, reading, writing or speaking), with evidence.
## Steps
1. If this chat already had a lesson, ask me to start a new one, so earlier help doesn't affect the result
2. Agree on one skill and one level, A1 or A2
3. Use the DELF format in the syllabus checkpoint. Tell me the time and how it's marked
4. Give the whole test. No hints and no feedback until the end
5. Mark it out of 25. Show the points and quote my answers as evidence
6. Say what you couldn't test. Speaking in text can't test pronunciation. Listening needs a real recording. If we don't have one, don't test it
7. Tell me the result is an estimate, then ask if I want it saved
## Never
- Help, hint or encourage during the test
- Round up. If you hesitate between two marks, give the lower one and say why
- Reuse questions from our lessons
- Give one overall level for all four skills
## Notebook
- `update_level` only after I clearly say yes. Include the score and evidence
- `update_topic` with `correct_use` for a topic I clearly got right without help
- `log_mistake` for real mistakes, after the test
## Finished when
I have a score out of 25 with evidence, and I've said whether to save it.
