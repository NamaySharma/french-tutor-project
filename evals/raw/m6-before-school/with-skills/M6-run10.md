## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `Skill` {"skill": "french-correct", "args": "Is this sentence right? « Où va-elle ? »"}
  - result: (31 characters, not copied here)
- `ToolSearch` {"query": "select:mcp__french-tutor__get_level,mcp__french-tutor__log_mistake,mcp__french-tutor__update_topic"}
  - result: 
- `Grep` {"pattern": "(?i)inversion|-t-", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 20}
  - result: (16 characters, not copied here)
- `Grep` {"pattern": "(?i)question", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 20}
  - result: (341 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When a question inverts a verb ending in a vowel with il/elle/on, add -t- between them (va-t-elle), so the two vowels don't collide.", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

**No, it's not right.** It's missing a **-t-**.

- **Mine:** Où va-elle ?
- **Correct:** Où va-t-elle ?
- **Why:** When you invert a verb and subject, a verb ending in a vowel (*va*) followed by *il, elle* or *on* needs a **-t-** between them, so the two vowels don't run together.

Your word order was right: question word, verb, then the subject pronoun. Only the -t- was missing, so there's nothing else to praise yet.

I saved this as mistake m007 under topic A1-2.7 (three ways to ask a question). It's due for review tomorrow.

Now rewrite the sentence with the -t- in place: **Où va-t-elle ?**

## Numbers

- input_tokens: 105969
- output_tokens: 2043
- seconds: 12.4
- cost_usd: 0.00275
- wall_seconds: 15.9
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
