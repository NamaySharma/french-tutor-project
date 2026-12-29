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
- `Grep` {"pattern": "(?i)inversion|-t-", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 30}
  - result: (16 characters, not copied here)
- `Grep` {"pattern": "(?i)question|interrogat", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 30}
  - result: (341 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When the verb ends in a vowel and the pronoun il/elle/on follows it in a question, a -t- goes between them (va-t-elle, a-t-il, parle-t-il).", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

**Not quite.** The sentence is almost right, but it's missing a **-t-**.

- **Your sentence:** Où va-elle ?
- **Correct:** Où va-t-elle ? (Where is she going?)
- **Why:** When a verb ends in a vowel and the question inverts it with *il*, *elle* or *on*, you add **-t-** between them to keep the sound smooth: *va-t-elle*, *a-t-il*, *parle-t-il*.

This is a real grammar mistake, not a typo, so I've saved it to your notebook (m007). It's under A1-2.7, "Three ways to ask a question." The syllabus doesn't list the -t- rule by name, so that topic is the closest fit.

**What you did well:** you put the question word first and inverted the verb and pronoun, which is the right structure. Only the -t- was missing.

Your level is not tested yet, so I can't say where you stand. Please rewrite this one, with the -t-, in a new sentence of your own: **"Où part-il ?"** (Where is he leaving?) Use a different verb, such as *habiter* or *travailler*, with *il* or *elle*.

## Numbers

- input_tokens: 108826
- output_tokens: 2369
- seconds: 14.8
- cost_usd: 0.00373
- wall_seconds: 19.1
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
