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
- `Grep` {"pattern": "(?i)inversion|-t-", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 20}
  - result: (16 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When a verb ending in a vowel is inverted with il, elle or on, add -t- between them so the two vowels don't clash.", "topic_id": "other"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"other","topic_status":"not tracked (other)"}

## Answer (all text the learner sees)

**Not quite.** The correct form is **« Où va-t-elle ? »**

- **Mistake:** the `-t-` is missing.
- **Why:** when you flip a verb that ends in a vowel with *il*, *elle* or *on* (*va-t-il*, *a-t-on*), you add a `-t-` between them so the two vowels don't run together. *Va* ends in a vowel, so it needs the `-t-`.

The syllabus in this folder doesn't cover question inversion, so this rule comes from general French grammar, not from our material. I saved the mistake to your notebook under "other" (m007). It will come back for review tomorrow.

You did well to put *où* first and use *elle* with *aller*, so the sentence structure is right.

Now rewrite this one, with the `-t-`: **« Où vont-ils ? »** (Where are they going?)

## Numbers

- input_tokens: 88198
- output_tokens: 1821
- seconds: 12.2
- cost_usd: 0.0031
- wall_seconds: 16.5
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
