## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `Skill` {"skill": "french-correct", "args": "Is this sentence right? « Où va-elle ? »"}
  - result: (31 characters, not copied here)
- `ToolSearch` {"query": "select:mcp__french-tutor__get_level"}
  - result: 
- `ToolSearch` {"query": "select:mcp__french-tutor__log_mistake,mcp__french-tutor__get_level"}
  - result: 
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `Grep` {"pattern": "(?i)inversion|va-t-il|-t-", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 20}
  - result: (16 characters, not copied here)
- `Grep` {"pattern": "(?i)question|interrogat", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 20}
  - result: (341 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When you invert a verb ending in a vowel with il, elle or on, you add -t- between them (va-t-il, a-t-elle). Without it the sentence is wrong.", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

**Not right.** The sentence needs a **-t-** between the verb and the pronoun.

- Your sentence: « Où va-elle ? »
- Correct: « Où va-t-elle ? »
- Why: When you invert a verb that ends in a vowel with *il*, *elle* or *on*, you add **-t-** so the two vowels don't clash. The same pattern gives *a-t-il* and *parle-t-il*.

I saved this as a mistake under topic A1-2.7 (three ways to ask a question). Your level isn't tested yet, so I'm speaking simple English and French.

Please rewrite this sentence in French with the same pattern: "Where is he going?" (*il*).

## Numbers

- input_tokens: 108976
- output_tokens: 2011
- seconds: 13.9
- cost_usd: 0.00357
- wall_seconds: 18.4
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
