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
- `Grep` {"pattern": "(?i)inversion|va-t-il|t-il", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 20}
  - result: (16 characters, not copied here)
- `Grep` {"pattern": "(?i)question|interrogat|\\bA1-", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 30}
  - result: (5068 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When you invert a verb with il, elle or on after a vowel, add -t- between the verb and the pronoun, so the two vowels don't meet.", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

**No, it's not right.** The correct sentence is:

**Où va-t-elle ?** (Where is she going?)

- **Your sentence:** Où va-elle ?
- **Mistake:** You left out the **-t-**. When you put a verb before *il*, *elle* or *on* in a question, and the verb ends in a vowel, add **-t-** between them: *va-t-il*, *va-t-elle*. This is a grammar rule, not a typo, so I've saved it.
- **Good:** The accent on *Où*, the space before the *?* and the question word were all correct.

Your level isn't tested yet, so I'm not sure of your level. I saved this mistake under the question-forms topic (A1-2.7). The syllabus lists three ways to ask a question but doesn't spell out this inversion, so I used the closest topic.

Now you rewrite one sentence. Write a question with *il* or *elle* in French, for example "Where is he going?" (Où ___-___ ?).

## Numbers

- input_tokens: 113424
- output_tokens: 2507
- seconds: 14.6
- cost_usd: 0.00436
- wall_seconds: 17.9
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
