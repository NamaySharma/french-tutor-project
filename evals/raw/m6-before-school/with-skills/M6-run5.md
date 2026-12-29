## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `Skill` {"skill": "french-correct", "args": "Is this sentence right? « Où va-elle ? »"}
  - result: (31 characters, not copied here)
- `ToolSearch` {"query": "select:mcp__french-tutor__get_level"}
  - result: 
- `ToolSearch` {"query": "select:mcp__french-tutor__log_mistake"}
  - result: 
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `Grep` {"pattern": "(?i)inversion|-t-", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 20}
  - result: (16 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When you invert a verb and subject in a question, and the verb ends in a vowel (va), add -t- between them for the sound: va-t-il, va-t-elle, a-t-il.", "topic_id": "other"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"other","topic_status":"not tracked (other)"}

## Answer (all text the learner sees)

**Not quite.** « Où va-elle ? » is missing a sound.

- **Mistake:** « Où va-elle ? »
- **Correct:** « Où va-t-elle ? »
- **Why:** When a question puts the verb before the subject, and the verb ends in a vowel (*va*), you add **-t-** between them so the words flow. Other examples: *a-t-il*, *va-t-il*.

I searched the syllabus for "inversion" and "-t-" and found nothing, so this explanation is from general French grammar, not your course material. I logged it as a mistake (m007), so it will come back for review tomorrow.

Your accent and word order were fine. Your level isn't tested yet, so I'm using simple French.

**Now you try.** Rewrite this in French, using the same kind of question:

« Où va-t-il ? » is the model. Now write: **"Where is she going?"**

## Numbers

- input_tokens: 87818
- output_tokens: 2088
- seconds: 12.7
- cost_usd: 0.00256
- wall_seconds: 17.5
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
