## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `ToolSearch` {"query": "french-tutor get_level"}
  - result: 
- `Skill` {"skill": "french-correct", "args": "Is this sentence right? « Où va-elle ? »"}
  - result: (31 characters, not copied here)
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `ToolSearch` {"query": "select:mcp__french-tutor__log_mistake,mcp__french-tutor__update_topic"}
  - result: 
- `Grep` {"pattern": "(?i)inversion|va-t-il|t-elle", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 20}
  - result: (16 characters, not copied here)
- `Grep` {"pattern": "(?i)question", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 30}
  - result: (341 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When a verb ends in a vowel and the subject is il, elle or on in a question by inversion, add -t- between them for the sound: va-t-il, va-t-elle, a-t-on.", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

**No, it's not right.** The correct sentence is:

**« Où va-t-elle ? »** (Where is she going?)

**The mistake:** You missed the **-t-**. When a verb ends in a vowel and is followed by *il*, *elle* or *on* in a question, you add **-t-** between them so the sound flows. This is a grammar rule, not a typo.

- Où va-**t**-elle ?
- Parle-t-il français ?
- A-t-on fini ?

I saved this as a mistake under "Three ways to ask a question" (A1-2.7). Your level isn't tested yet, so I'm keeping this simple.

Now you try. Rewrite this one in French, using inversion with *il*: **"Where is he going?"**

## Numbers

- input_tokens: 113850
- output_tokens: 2069
- seconds: 13.7
- cost_usd: 0.00316
- wall_seconds: 18.5
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
