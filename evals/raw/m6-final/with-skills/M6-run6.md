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
- `Grep` {"pattern": "(?i)inversion|question", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 30}
  - result: (341 characters, not copied here)
- `Grep` {"pattern": "(?i)inver|-t-|t-il", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 30}
  - result: (16 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When you invert a verb ending in a vowel with il, elle or on, add -t- between them so the two vowels don't clash. \"va\" ends in a vowel, so it needs \"-t-\".", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

**Non, cette phrase n'est pas correcte.** Your level isn't tested yet, so I'm keeping the French simple.

- **Your sentence:** Où va-elle ?
- **Correct:** Où va-t-elle ?
- **Why:** When you turn a verb around to ask a question with *il*, *elle* or *on*, add **-t-** between them. "Va" ends in a vowel and "elle" starts with one, so the **-t-** keeps the two vowels apart.

The part you got right is the question word *où* at the start, and the verb *va*.

I saved this mistake to your notebook. It's the first time you've made it, so it's due for review tomorrow.

Now you rewrite one. Using the same pattern, write: **"Où est-il ?"** is one example. Please write your own: **"Où mange-t-il ?"** is another. Try this one: **"Où habite-t-elle ?"** (Where does she live?). Write it out and I'll check it.

## Numbers

- input_tokens: 108662
- output_tokens: 2371
- seconds: 15.4
- cost_usd: 0.00373
- wall_seconds: 20.2
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
