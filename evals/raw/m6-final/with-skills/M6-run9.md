## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `Skill` {"skill": "french-correct"}
  - result: (31 characters, not copied here)
- `ToolSearch` {"query": "select:mcp__french-tutor__get_level"}
  - result: 
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `ToolSearch` {"query": "select:mcp__french-tutor__log_mistake"}
  - result: 
- `Grep` {"pattern": "(?i)inversion|est-ce que|va-t-il|-t-", "path": "<project>\\syllabus", "output_mode": "content", "-n": true, "head_limit": 30}
  - result: (179 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When you invert a verb with il, elle or on, add -t- between the verb and the pronoun if the verb ends in a vowel. Here \"va\" ends in a vowel, so it needs \"-t-\".", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

**No, it's not quite right.** The correct form is **« Où va-t-elle ? »** (Where is she going?)

Your level is not tested yet, so I'm keeping this simple.

**The mistake:** When you flip the verb and the pronoun (*va elle* → *va-elle*) with **il, elle or on**, you add **-t-** between them if the verb ends in a vowel. "Va" ends in a vowel, so the -t- is needed to keep the sound smooth.

Other examples:
- Parle-t-il ? (Does he speak?)
- Mange-t-on ici ? (Do we eat here?)

I saved this mistake in your notebook under the topic "Three ways to ask a question" (A1-2.7). It will come back in your review tomorrow.

**What went well:** Your question word "Où" and the order of the sentence were right, so the only problem is the missing -t-.

**Your turn:** Rewrite this sentence as a question with **il**: "Il va au cinéma." (He goes to the cinema.)

## Numbers

- input_tokens: 88172
- output_tokens: 1970
- seconds: 12.5
- cost_usd: 0.00321
- wall_seconds: 15.9
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
