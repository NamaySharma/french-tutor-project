## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `Skill` {"skill": "french-correct", "args": "Check whether the sentence « Où va-elle ? » is correct."}
  - result: (31 characters, not copied here)
- `ToolSearch` {"query": "select:mcp__french-tutor__get_level"}
  - result: 
- `ToolSearch` {"query": "select:mcp__french-tutor__log_mistake"}
  - result: 
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `Grep` {"pattern": "(?i)inversion|question", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 30}
  - result: (341 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When you invert a verb that ends in a vowel with il, elle or on, add -t- between them (va-t-il, va-t-elle, va-t-on). Without it the sound clashes and the question is wrong.", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

**No, it's not right.** The correct form is **« Où va-t-elle ? »**

- **Your sentence:** Où va-elle ?
- **Correct:** Où va-t-elle ?
- **Why:** When you flip a verb and a pronoun (*il*, *elle*, *on*) to ask a question, add **-t-** between them. The verb *aller* ends in a vowel (*va*), so the -t- is needed to keep the sound smooth: *va-t-il*, *va-t-elle*, *va-t-on*.

I saved this mistake to your notebook under "Three ways to ask a question" (A1-2.7). It's the first time it's been logged, so it will come back in your review tomorrow. Your level hasn't been tested yet, so I can't say how far along this topic is.

Please rewrite this one in French: **"Where is he going?"** (use *il*, with the inversion).

## Numbers

- input_tokens: 89085
- output_tokens: 1986
- seconds: 12.9
- cost_usd: 0.00259
- wall_seconds: 17.5
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
