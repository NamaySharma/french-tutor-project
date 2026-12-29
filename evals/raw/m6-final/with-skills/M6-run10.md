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
- `Grep` {"pattern": "(?i)inversion|question", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 20}
  - result: (341 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When you invert a verb and a pronoun (va + elle), a -t- goes between them if the verb ends in a vowel. Use -t- before il, elle and on.", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

**No, it's not right.** The correct sentence is:

**« Où va-t-elle ? »**

**Why:** When you flip a verb and a pronoun to make a question, and the verb ends in a vowel, you add **-t-** between them. "va" ends in a vowel and "elle" starts with one, so the -t- keeps the sound smooth. The same rule applies to *il* and *on*: *Où va-t-il ?*, *Parle-t-on ?*

I saved this as mistake m007 under topic A1-2.7 ("Three ways to ask a question"). That's the closest syllabus topic, but the syllabus doesn't explicitly cover the -t- in inverted questions, so this rule comes from general French grammar, not from our material. The topic is now marked "not started", and you'll see it in review tomorrow.

**What you did well:** You used "Où" at the start of a question, and the rest of the sentence is clear, so the only fix is the -t-.

**Your turn:** Rewrite this with the same pattern, using *il*: "Where is he going?" (Hint: *aller*, "il va".)

## Numbers

- input_tokens: 106271
- output_tokens: 2231
- seconds: 14.6
- cost_usd: 0.00289
- wall_seconds: 17.9
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
