## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `Skill` {"skill": "french-correct", "args": "Check whether the sentence « Où va-elle ? » is correct."}
  - result: (31 characters, not copied here)
- `ToolSearch` {"query": "select:mcp__french-tutor__get_level"}
  - result: 
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `ToolSearch` {"query": "select:mcp__french-tutor__log_mistake"}
  - result: 
- `Grep` {"pattern": "(?i)inversion|-t-", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 20}
  - result: (16 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "In a question with inversion (verb + il/elle/on), a -t- goes between the verb and the pronoun when the verb ends in a vowel. Here \"va\" ends in a, so you need \"-t-\".", "topic_id": "other"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"other","topic_status":"not tracked (other)"}

## Answer (all text the learner sees)

**No, it's not correct.** The right form is **« Où va-t-elle ? »**

**Mistake (saved as m007):**
- Your sentence: « Où va-elle ? »
- Correct: « Où va-t-elle ? »
- Reason: When you turn a verb and *il/elle/on* around to ask a question, add **-t-** between them if the verb ends in a vowel. "Va" ends in *a*, so it needs the **-t-**.

**What you did well:** "Où" is the right question word, and "va" is the right form of *aller* for "she goes."

I couldn't find this rule in the syllabus or FSI files in this folder, so I saved it under "other" rather than a topic ID. Your level isn't tested yet, so I can't say how common this mistake is for you.

Now rewrite this one in French: **"Where does he go?"** (*Où va-t-il ?* is one answer, but try it yourself first.)

## Numbers

- input_tokens: 87618
- output_tokens: 1948
- seconds: 11.6
- cost_usd: 0.00315
- wall_seconds: 14.8
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
