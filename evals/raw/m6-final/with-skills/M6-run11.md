## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `ToolSearch` {"query": "select:mcp__french-tutor__get_level"}
  - result: 
- `Skill` {"skill": "french-correct", "args": "Is this sentence right? « Où va-elle ? »"}
  - result: (31 characters, not copied here)
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `ToolSearch` {"query": "select:mcp__french-tutor__log_mistake"}
  - result: 
- `Grep` {"pattern": "inversion|-t-", "path": "<project>\\syllabus", "output_mode": "content", "-i": true, "head_limit": 20}
  - result: (16 characters, not copied here)
- `Glob` {"pattern": "**/*", "path": "<project>\\syllabus"}
  - result: (71 characters, not copied here)
- `Grep` {"pattern": "(?i)question|interrog|inver|où", "path": "<project>\\syllabus\\a1-a2\\syllabus.md", "output_mode": "content", "-n": true}
  - result: (282 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When you flip a verb and a subject pronoun with a vowel (il/elle/on), add -t- between them. \"va-elle\" is missing the -t-.", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

**Not quite.** The sentence is almost right, but it's missing a sound.

- **Your sentence:** Où va-elle ?
- **Correct:** Où va-t-elle ? (Where is she going?)
- **Why:** When you flip the verb and the subject (*va-elle*), and the verb ends in a vowel, you add **-t-** between them. You need it for *il* and *elle*, and for *on*.

You used *où* and *va* correctly. That's the right question word and the right verb.

I saved this mistake under A1-2.7 (three ways to ask a question). It will come back for review tomorrow. Your level is not tested yet, so I kept this simple.

Please rewrite this sentence with the -t-: **"Où est-ce que... "** is not needed here. Try: *Où est-il ?* (Where is he?)

## Numbers

- input_tokens: 126159
- output_tokens: 1982
- seconds: 16.7
- cost_usd: 0.00297
- wall_seconds: 20.3
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
