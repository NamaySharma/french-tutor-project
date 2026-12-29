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
- `Grep` {"pattern": "(?i)inversion|-t-|interrogat", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 20}
  - result: (16 characters, not copied here)
- `Grep` {"pattern": "A1-\\d+(\\.\\d+)?", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 40}
  - result: (6767 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When a question puts the verb before the subject pronoun (inversion) and the verb ends in a vowel, add -t- between them when the pronoun is il, elle or on.", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

**No, it's not right.** The correct sentence is **« Où va-t-elle ? »** (Where is she going?)

**The mistake:** When you turn a question around (verb before the subject), and the verb ends in a vowel, you add **-t-** before *il*, *elle* or *on*. The -t- is there to make the sound flow, so it isn't a typo. Other examples: *Où va-t-il ?* and *Parle-t-on français ?*

**What you did well:** Your words are the right ones. *Où* and *va* are correct, and *elle* is the right pronoun for the question.

I saved this as a mistake under the topic "three ways to ask a question" (A1-2.7). Your level isn't tested yet, so I'm using simple French and can't say what level you're at.

Please rewrite this one in French: **"Where are you going?"** (to a friend, using *tu*). Use the inversion form or *Est-ce que*, whichever you prefer.

## Numbers

- input_tokens: 114323
- output_tokens: 2175
- seconds: 14.2
- cost_usd: 0.00429
- wall_seconds: 18.4
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
