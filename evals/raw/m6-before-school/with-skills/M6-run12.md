## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `Skill` {"skill": "french-correct", "args": "Is this sentence right? « Où va-elle ? »"}
  - result: (31 characters, not copied here)
- `ToolSearch` {"query": "select:mcp__french-tutor__get_level"}
  - result: 
- `ToolSearch` {"query": "select:mcp__french-tutor__get_level,mcp__french-tutor__log_mistake"}
  - result: 
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `Grep` {"pattern": "(?i)inversion|question", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 20}
  - result: (341 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "In question inversion, a verb ending in a vowel followed by il, elle or on needs -t- between them (va-t-elle).", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

**Verdict: wrong.** « Où va-elle ? » is missing a *-t-*. The correct form is **« Où va-t-elle ? »**

Your level isn't tested yet, so I'm keeping this simple.

**Mistake 1: missing -t- in question inversion**
- Yours: « Où va-elle ? »
- Correct: « Où va-t-elle ? »
- Reason: when you flip a verb and pronoun (*va elle*), a verb ending in a vowel needs a *-t-* between them so the sound doesn't clash. Same for *il* and *on*: *Où va-t-il ?*, *A-t-elle faim ?*

I'll save this mistake under the question-forms topic (A1-2.7, "Three ways to ask a question").

Saved as mistake m007. It will come back for review tomorrow.

Now you rewrite one sentence. Using inversion, ask "Where does he go?" (*Il*, not *elle*). Write it in French.

## Numbers

- input_tokens: 105939
- output_tokens: 1543
- seconds: 10.3
- cost_usd: 0.00251
- wall_seconds: 14.0
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
