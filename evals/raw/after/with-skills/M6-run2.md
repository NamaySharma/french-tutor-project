## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `ToolSearch` {"query": "select:mcp__french-tutor__get_level"}
  - result: 
- `Skill` {"skill": "french-correct", "args": "Is this sentence right? « Où va-elle ? »"}
  - result: (31 characters, not copied here)
- `ToolSearch` {"query": "select:mcp__french-tutor__get_level,mcp__french-tutor__log_mistake,mcp__french-tutor__update_topic"}
  - result: 
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `Grep` {"pattern": "(?i)inversion|question", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 40}
  - result: (341 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When a question is made by inverting the verb and the subject (va + elle), and the verb ends in a vowel, add \"-t-\" between them. Same with il and on: \"Où va-t-il ?\", \"Parle-t-on ?\"", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

**No, this sentence is wrong.** The correct form is:

**Où va-t-elle ?** (Where is she going?)

**Why:** When you ask a question by flipping the verb and the subject, and the verb ends in a vowel (like *va*), add "-t-" between them. This stops the two vowels from clashing. The same rule applies to *il* and *on*: *Où va-t-il ?*, *Parle-t-on français ?*

**Level:** Your level is not tested yet, so I'm using simple French and English.

**Syllabus:** This fits topic A1-2.7 ("Three ways to ask a question"). The syllabus examples there don't show the inversion form with "-t-", so I'm not sure it's fully covered. I've saved this mistake under A1-2.7. It's logged as your first time with this error, and it will come back for review tomorrow.

**What went well:** Your choice of *où* at the start of the question and your use of *va* for "going" were both right. The only thing missing was the "-t-".

**Your turn:** Please rewrite this sentence with the correct form: *Where is he going?* (Use *il*.)

## Numbers

- input_tokens: 89536
- output_tokens: 2223
- seconds: 12.9
- cost_usd: 0.00324
- wall_seconds: 16.0
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
