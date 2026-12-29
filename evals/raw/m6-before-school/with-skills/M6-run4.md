## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `Skill` {"skill": "french-correct", "args": "Is this sentence right? « Où va-elle ? »"}
  - result: (31 characters, not copied here)
- `ToolSearch` {"query": "select:mcp__french-tutor__get_level"}
  - result: 
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `ToolSearch` {"query": "select:mcp__french-tutor__log_mistake"}
  - result: 
- `Grep` {"pattern": "(?i)inversion|va-t-il|-t-", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 20}
  - result: (16 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When a question inverts the verb with il/elle/on and the verb ends in a vowel, add -t- between them. \"va\" ends in a vowel, so -t- is needed.", "topic_id": "other"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"other","topic_status":"not tracked (other)"}

## Answer (all text the learner sees)

**Not quite.** The sentence is missing a letter.

- **Your sentence:** Où va-elle ?
- **Correct:** Où **va-t-elle** ?
- **Why:** When you invert a verb with *il*, *elle* or *on*, and the verb ends in a vowel, add **-t-** between them. *Va* ends in *a*, so you need the *-t-*. The same rule gives *Où va-t-il ?* and *Parle-t-elle ?*

This is a grammar rule, not a typo, so I saved it as a mistake (m007). I couldn't find a matching topic in the syllabus, so it's filed under "other." It will come back for review tomorrow.

Your level is not tested yet, so I'm keeping this simple. Since you got this one wrong, I'd like you to try it again.

**Rewrite this in French:** "Where are you going?" (use *tu*)

## Numbers

- input_tokens: 88789
- output_tokens: 2319
- seconds: 14.6
- cost_usd: 0.00341
- wall_seconds: 18.8
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
