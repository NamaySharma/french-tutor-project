## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `Skill` {"skill": "french-correct", "args": "Is this sentence right? « Où va-elle ? »"}
  - result: (31 characters, not copied here)
- `ToolSearch` {"query": "select:mcp__french-tutor__get_level"}
  - result: 
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `ToolSearch` {"query": "select:mcp__french-tutor__log_mistake,mcp__french-tutor__update_topic"}
  - result: 
- `Grep` {"pattern": "(?i)inversion|va-t-il|question", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 30}
  - result: (341 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When you invert a verb and subject in a question and the verb ends in a vowel (va), add \"-t-\" between them: va-t-il, va-t-elle. Without it, the sentence sounds broken.", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

Your level isn't tested yet, so I'm keeping the French simple.

**Not quite.** « Où va-elle ? » is missing the **-t-**.

- **Your sentence:** Où va-elle ?
- **Correct:** Où va-t-elle ? (Where is she going?)
- **Why:** When the verb ends in a vowel and you invert it with a pronoun (*il*, *elle*, *on*), put **-t-** between them: *va-t-il*, *va-t-elle*.

Your question word *Où* and the verb *va* are right. I've saved this mistake under the syllabus topic A1-2.7 (three ways to ask a question). It's marked as a real mistake, so it will come back for review.

Now rewrite this one in French:

**« Où est-ce que tu vas ? »** → change it to ask *Où va-t-il ?* (Where is he going?) with the inverted form, and give me the sentence.

## Numbers

- input_tokens: 88607
- output_tokens: 1886
- seconds: 11.8
- cost_usd: 0.0032
- wall_seconds: 16.1
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
