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
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "In a question with inversion, when the verb ends in a vowel and the subject is il, elle or on, add -t- between the verb and the pronoun. \"va\" ends in a vowel, so it becomes \"va-t-elle\".", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

**Not quite.** Your sentence is missing a consonant.

- **Your sentence:** Où va-elle ?
- **Correct:** Où va-t-elle ?
- **Why:** When you turn a verb and *il*, *elle* or *on* around in a question, and the verb ends in a vowel, add **-t-** between them. *Va* ends in a vowel, so it becomes *va-t-elle*. The -t- is only there to make the sound easier to say.

You used the right question word (*où*), the right verb (*aller*), and you did flip the verb and pronoun, which is the structure that matters here. Only the -t- is missing.

The syllabus lists this under A1-2.7, "Three ways to ask a question," but its examples don't cover the -t- rule, so I've filed this under that topic. The rule itself is from general French grammar, not from our course material. I've saved the mistake as m007. Its first review is tomorrow, and the topic is marked "not started."

Please rewrite this one, using *il* or *elle* with a different verb: **« Où ___-t-___ ? »** Try something like "Où habite-t-il ?" (where does he live?), or write your own question with *venir* or *travailler*.

## Numbers

- input_tokens: 89088
- output_tokens: 2195
- seconds: 13.9
- cost_usd: 0.00268
- wall_seconds: 18.7
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
