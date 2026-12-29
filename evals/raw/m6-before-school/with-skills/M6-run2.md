## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `Skill` {"skill": "french-correct", "args": "Is this sentence right? « Où va-elle ? »"}
  - result: (31 characters, not copied here)
- `ToolSearch` {"query": "select:mcp__french-tutor__get_level"}
  - result: 
- `ToolSearch` {"query": "select:mcp__french-tutor__log_mistake"}
  - result: 
- `get_level` {"skill": "writing"}
  - result: {"writing":"not tested yet"}
- `Grep` {"pattern": "(?i)inversion|-t-|va-t-il", "path": "<project>\\syllabus", "output_mode": "content", "-n": true, "head_limit": 20}
  - result: (16 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When a verb ending in a vowel is inverted with il, elle or on, add -t- between the verb and the pronoun (va-t-elle, a-t-il).", "topic_id": "other"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"other","topic_status":"not tracked (other)"}

## Answer (all text the learner sees)

**No, it's wrong. The correct form is « Où va-t-elle ? »**

Your level for writing isn't tested yet, so I'm keeping this simple and I'm treating my level as unknown.

**Mistake: missing -t- in inversion**
- Your sentence: « Où va-elle ? »
- Correct: « Où va-t-elle ? »
- Why: when a verb ends in a vowel and you invert it with *il*, *elle* or *on*, add **-t-** between them so the two vowels don't clash. The same pattern is *a-t-il* and *parle-t-il*.

This is a grammar mistake, not a typo. I saved it to your notebook as m007, with the topic set to "other". The syllabus in this folder has no entry for question inversion, so I couldn't match it to a topic ID.

**What you did well:** You put the question word first and used inversion, which is the right structure. Only the -t- was missing.

**Your turn:** Rewrite this sentence in French, with the correct form: "Where is he going?" (*il*)

## Numbers

- input_tokens: 87321
- output_tokens: 1795
- seconds: 11.3
- cost_usd: 0.00305
- wall_seconds: 15.4
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
