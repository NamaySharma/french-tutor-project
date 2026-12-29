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
- `Grep` {"pattern": "(?i)inversion", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 20}
  - result: (16 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When a question uses inversion (verb before a pronoun) and the verb ends in a vowel, add -t- between them so the sound is smooth: a-t-il, va-t-elle.", "topic_id": "other"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"other","topic_status":"not tracked (other)"}

## Answer (all text the learner sees)

**Not quite.** Your sentence is almost right, but one small piece is missing.

- **Your sentence:** Où va-elle ?
- **Correct sentence:** Où va-t-elle ?
- **Why:** When you turn a verb and a pronoun around to ask a question, and the verb ends in a vowel, add **-t-** between them to keep the sound smooth: *a-t-il, va-t-elle, parle-t-il*.

You used **où** and the verb **va** correctly. The only problem is the missing **-t-**.

I saved this as mistake m007. It's the first time it has come up, so it will come back for review tomorrow. The syllabus folder has no entry for question inversion, so I didn't attach it to a topic.

My level is not tested yet, so I can't say what level this belongs to.

Please rewrite this sentence with the correction: **"Where is he going?"** (*il*).

## Numbers

- input_tokens: 87851
- output_tokens: 1920
- seconds: 11.7
- cost_usd: 0.00246
- wall_seconds: 15.6
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
