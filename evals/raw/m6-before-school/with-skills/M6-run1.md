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
- `Grep` {"pattern": "(?i)inversion|question", "path": "<project>\\syllabus", "output_mode": "content", "-n": true, "head_limit": 30}
  - result: (341 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When a verb ending in a vowel is followed by the pronoun il, elle or on in a question (inversion), add -t- between them: va-t-elle, a-t-il. Without it the sentence is not correct French.", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

**No, the sentence is wrong.** It's missing a **-t-**.

- **Your sentence:** Où va-elle ?
- **Correct:** Où va-t-elle ? (Where is she going?)

**Why:** When a question inverts the verb and the pronoun *il*, *elle* or *on*, French puts **-t-** between them if the verb ends in a vowel. So *va* becomes *va-t-elle*, and *a* becomes *a-t-il*. Without it, the sentence isn't correct French, even though the word order is right.

The syllabus lists this under A1-2.7 (three ways to ask a question) but doesn't spell out the -t- rule, so that explanation is from general French grammar, not the FSI material. I've saved the mistake under A1-2.7 as m007. Its first review is tomorrow.

Your level is not tested yet, so I can't say where you stand on this.

Nothing in the sentence was used correctly, so I have no praise to give here. Placing *Où* at the front was right.

**Please rewrite this one:** *Where are they going?* (use *ils*, and the verb *aller*). Write it in French.

## Numbers

- input_tokens: 89138
- output_tokens: 2185
- seconds: 13.0
- cost_usd: 0.00271
- wall_seconds: 18.0
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
