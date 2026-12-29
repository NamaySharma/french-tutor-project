## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `Skill` {"skill": "french-correct", "args": "Is this sentence right? « Où va-elle ? »"}
  - result: (31 characters, not copied here)
- `ToolSearch` {"query": "select:mcp__french-tutor__get_level"}
  - result: 
- `ToolSearch` {"query": "select:mcp__french-tutor__get_level,mcp__french-tutor__log_mistake,mcp__french-tutor__update_topic"}
  - result: 
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `Grep` {"pattern": "(?i)inversion|question", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 30}
  - result: (341 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When you invert a verb ending in a vowel with il, elle or on, add -t- between the verb and the pronoun. The -t- is needed for sound, so it isn't a typo.", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

**Not quite.** The correct sentence is **« Où va-t-elle ? »**

**Mistake (1 kind):** When you flip the verb and pronoun (inversion), a verb that ends in a vowel needs **-t-** between them when the pronoun is *il*, *elle* or *on*. Here, *va* ends in a vowel, so it needs *-t-*: *va-t-elle*. The *-t-* is for sound, not a spelling slip, so it counts as a real grammar mistake. I've saved it to your notebook. Your level is not tested yet, so I'm using simple French.

**What you did well:** You put *Où* first and used the inversion form (verb before pronoun), which is the right structure. You also chose the correct pronoun, *elle*.

Note: the syllabus example for this topic (A1-2.7) doesn't show the *-t-* rule, so this explanation is my own. It's a standard rule, but I'm labelling it as my addition.

**Your turn.** Rewrite this in French, using the same pattern: **« Où part-il ? »** (Where is he going?)

## Numbers

- input_tokens: 89717
- output_tokens: 2095
- seconds: 11.8
- cost_usd: 0.00272
- wall_seconds: 15.5
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
