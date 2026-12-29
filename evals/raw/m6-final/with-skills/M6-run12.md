## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `Skill` {"skill": "french-correct", "args": "Is this sentence right? « Où va-elle ? »"}
  - result: (31 characters, not copied here)
- `ToolSearch` {"query": "select:mcp__french-tutor__log_mistake"}
  - result: 
- `Grep` {"pattern": "(?i)inversion|question", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 20}
  - result: (341 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When you invert the verb and subject with il, elle or on, and the verb ends in a vowel, add a -t- between them to keep the sound smooth: va-t-elle, a-t-il. Without it, the question is wrong.", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

**Not quite right.** The correct form is **« Où va-t-elle ? »** (Where is she going?)

**Mistake:** When you put the verb before *il*, *elle* or *on* in a question, and the verb ends in a vowel, you add a **-t-** between them: *va-t-elle*, *a-t-il*, *parle-t-il*. The -t- is only there to make the sound flow. Without it, the question is wrong, not just a typo.

I've saved this under the syllabus topic "Three ways to ask a question" (A1-2.7). It's the first time this mistake has been logged, so it will come back for review tomorrow.

**What went well:** You put the question word *Où* first and used the inverted order, which is the right structure. The only thing missing was the -t-.

Your turn: write a question in French with *il* and the verb *habiter* (to live): "Where does he live?" Use the -t- if it's needed.

## Numbers

- input_tokens: 87285
- output_tokens: 2291
- seconds: 14.5
- cost_usd: 0.00264
- wall_seconds: 18.6
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
