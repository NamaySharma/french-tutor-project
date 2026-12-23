# MCP server: spec

Draft 1, 23 Dec 2026. What the server must do. Feature F7 (Remember) in the PRD.

## 1. The idea
Claude teaches. The server keeps the notebook. It has no AI: it checks, saves, counts and returns.

- **Claude judges the French**: was that sentence correct?
- **The server applies the rules**: is this topic mastered? What is due today?

## 2. Setup
| Choice | Decision |
|---|---|
| Runs | On my computer (Windows), started by Claude Desktop (stdio) |
| Language | Python, official MCP library |
| Offers | Tools only. No resources or prompts |
| Data | JSON files in a folder outside the project |
| Data location | Set by `FRENCH_TUTOR_DATA`. If it isn't set, the server refuses to start and says why. It never falls back to sample data |
| Syllabus | Read from `syllabus/a1-a2/syllabus.md`. The server never writes to it |

## 3. The 11 tools
The "use" and "don't use" lines must be in each tool's description, because that is all Claude sees when choosing.

### Look something up (changes nothing)

**`get_level(skill?)`**
- Use: to set the difficulty. Don't use: to choose a topic (`get_progress`)
- Returns: per skill, the level, score, date and evidence, or "not tested yet"

**`get_progress(level, unit?)`**
- Use: to choose what to teach next. Don't use: to judge my level (`get_level`)
- Returns: for the level, % mastered and the next topic to teach. For each unit, how many topics are `not started`, `learning` and `mastered`. For each skill, the same three counts across the whole level, not per unit. With a unit: the list of its topics
- Next topic = the first `not started` topic, in syllabus order

**`get_review_items(count = 10, max 20)`**
- Use: at the start of a session. Don't use: to study patterns (`get_mistakes`)
- Returns: phrases and mistakes due today or earlier, oldest first

**`get_mistakes(topic_id?, days?, limit = 20)`**
- Use: to find what keeps going wrong. Don't use: for daily review (`get_review_items`)
- Returns: matching mistakes, most frequent first

**`get_session_history(days = 7, max 30)`**
- Use: to pick up where we stopped. Don't use: to find one mistake (`get_mistakes`)
- Returns: short summaries, newest first

### Write something down

**`log_mistake(phrase, correction, reason, topic_id)`**
- Use: for a real mistake. Don't use: for correct sentences, typos or doubtful cases
- `topic_id` is a syllabus ID, or `other` if no topic fits
- Refuses if phrase and correction are the same
- Same correction and topic already saved: raises its count, no second entry
- Sets the topic's count to 0. A `mastered` topic goes back to `learning`. A `not started` topic stays `not started`, so it still gets taught
- First review: tomorrow

**`save_phrase(french, english, topic_id?)`**
- Use: for a useful phrase I'm learning. Don't use: for every new word
- Refuses duplicates. First review: tomorrow

**`record_review(item_id, correct)`**
- Use: right after I answer a review item. Don't use: for a new mistake (`log_mistake`)
- Right: next review after 3, 7, 14, then 30 days. Wrong: tomorrow, and the steps restart
- Wrong on a saved mistake also sets that topic's count to 0, and a `mastered` topic goes back to `learning`
- Right answers don't add to the topic's count, because a review question is a prompt

**`update_topic(topic_id, event, evidence)`**
- `event` is `taught` or `correct_use`
- Use `taught`: after explaining a topic. It moves to `learning`, count unchanged
- Use `correct_use`: when I used it correctly without help, or got it right in the level test. Evidence = what I said or did
- Don't use: if I was prompted, corrected or copied
- Claude can't set "mastered". The server decides (section 4)
- Refuses the same evidence twice for the same topic on the same day
- Returns: the new count and status, and what is still missing

**`update_level(skill, cefr, score, evidence, confirmed)`**
- Use: after a complete level test of that skill. Don't use: after a good conversation
- `cefr` is the level that was tested (A1 or A2), `score` is out of 25
- Refuses without evidence, or if `confirmed` isn't true. Claude must ask me first
- 15/25 or more: that becomes the skill's level. Below: saved as an attempt, level unchanged
- Every result stays in the history

**`save_session(duration_minutes, completed, skipped, notes)`**
- Use: once, when the session ends
- A second session on the same day is added, never replaces the first

## 4. The mastery rule
The rule itself is in the syllabus. In code:

1. `correct_use` adds 1. A mistake sets the count to 0
2. Mastered = count of 4 or more, **and** those uses fall on at least 2 different days
3. 4 uses on one day: stays `learning`. One more on another day completes it

## 5. Data files
In the data folder. Created empty if missing.

**`levels.json`**
```json
{ "speaking": { "cefr": null, "score": null, "tested": null, "evidence": null, "history": [] } }
```
Same for `listening`, `reading`, `writing`. `null` means not tested.

**`progress.json`**: only topics that have started
```json
{ "A1-7.5": { "status": "learning", "count": 2,
  "uses": [ { "date": "2027-01-04", "evidence": "Je suis allé au marché" } ],
  "mastered_on": null } }
```

**`mistakes.json`**
```json
[ { "id": "m001", "topic_id": "A1-7.5",
  "phrase": "J'ai allé au cinéma", "correction": "Je suis allé au cinéma",
  "reason": "aller uses être", "times": 1, "dates": ["2027-01-05"],
  "next_review": "2027-01-06", "review_step": 0 } ]
```

**`phrases.json`**
```json
[ { "id": "p001", "french": "Ça marche", "english": "That works", "topic_id": null,
  "added": "2027-01-05", "next_review": "2027-01-06", "review_step": 0 } ]
```

**`sessions/YYYY-MM-DD.json`**: a list, one entry per session
```json
[ { "duration_minutes": 28, "completed": ["review", "A1-7.5"], "skipped": ["conversation"], "notes": "Short on time" } ]
```

`class-notes/` is also there, for Part 4. The server ignores it for now.

## 6. Safety
- No delete tool
- Never overwrite a file it can't read. Stop and say which file is broken
- Save to a temporary file first, then swap it in, so a crash can't leave half a file
- Read and write in UTF-8, so accents work on Windows
- Never print to standard output, because it breaks the connection with Claude Desktop. Use standard error

## 7. Errors
Every error says what was wrong and what to do next.

- Bad: `invalid input`
- Good: `Topic A1-9.2 doesn't exist. A1 has units 1 to 7. Call get_progress to see valid topics.`

## 8. Tests
Use a temporary copy of `sample-data/`, a fake learner.

**Rules**
1. The syllabus loads with 51 A1 topics and 56 A2 topics
2. 4 correct uses on one day: still `learning`
3. 4 correct uses over 2 days: `mastered`
4. 3 correct, 1 mistake, 1 correct: the count is 1
5. A mistake on a mastered topic: `learning`, count 0
6. `taught` on a new topic: `learning`, count 0, and `get_progress` moves to the next one
7. A mistake on a `not started` topic: still offered as a topic to teach

**Saving**

8. The same mistake twice: one entry, `times` is 2
9. Phrase same as correction: refused
10. Two sessions in one day: both kept
11. `é`, `ç` and `œ` are the same after saving and loading
12. A broken file: clear error, file untouched

**Limits**

13. `update_level` without evidence or confirmation: refused
14. A score of 14/25: saved as an attempt, level unchanged
15. An unknown topic: an error that says what to do
16. No data folder set: the server doesn't start and explains why

**Progress**

17. In `get_progress`, the three counts of each unit add up to its number of topics, and a topic that trains several skills is counted once in its unit

**By hand, in Claude Desktop (me):** does Claude pick the right tool, and leave them alone when it should? First check the pairs `get_level` / `get_progress` and `get_review_items` / `get_mistakes`.

## 9. What the server can't protect against
- Claude missing a mistake, or marking a correct sentence as wrong. The server only knows what Claude reports
- Claude sending `confirmed: true` without asking me. The real protection is the approval window in Claude Desktop, so I shouldn't choose "always allow" for `update_level`

Both are tested in Part 6.

## 10. Not in Part 1
Schedule and cadence, lessons, level test questions, class notes, phone access.

## 11. Done when
- Tests 1 to 17 pass
- I added the server to Claude Desktop myself
- I can explain why each tool exists
