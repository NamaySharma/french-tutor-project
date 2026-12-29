## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `ToolSearch` {"query": "select:mcp__french-tutor__get_level"}
  - result: 
- `Skill` {"skill": "french-correct", "args": "Is this sentence right? « Où va-elle ? »"}
  - result: (31 characters, not copied here)
- `ToolSearch` {"query": "select:mcp__french-tutor__log_mistake,mcp__french-tutor__get_level"}
  - result: 
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `Grep` {"pattern": "(?i)inversion|question", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 30}
  - result: (341 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When you invert a verb with il or elle and the verb ends in a vowel, add -t- between them so the two vowels don't clash. Same for a-t-il, parle-t-elle.", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

**No, the sentence is not right.** It's missing one letter: **« Où va-t-elle ? »**

**The mistake:** « Où va-elle ? » → « Où va-t-elle ? »

**Why:** When you flip a verb and a subject (*va elle* → *va-t-elle*) and the verb ends in a vowel, you put **-t-** between them. This stops the two vowels from clashing. The same rule applies to *Il parle* → *Parle-t-il ?* and *Elle habite* → *Habite-t-elle ?*

Your word order was the right idea. Only the **-t-** is missing. This is a real grammar point, not a typo, so I saved it. It's logged under the topic "three ways to ask a question" (A1-2.7). Your level isn't tested yet, so I'm keeping this simple.

**Your turn:** Rewrite this sentence correctly: *« Où habite-elle ? »* (Where does she live?) Or make your own question with *il* or *elle* and a verb that ends in a vowel.

## Numbers

- input_tokens: 106706
- output_tokens: 1838
- seconds: 11.6
- cost_usd: 0.00336
- wall_seconds: 16.0
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
