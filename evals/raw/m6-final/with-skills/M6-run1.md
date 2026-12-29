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
- `Grep` {"pattern": "(?i)inversion|-t-|question", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 20}
  - result: (341 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When a verb ending in a vowel is inverted with il, elle or on, add -t- between them. The -t- joins the two vowels, so the sentence is not wrong only because of spelling: it is the rule for this question form.", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

Your sentence is **not correct**. The right form is:

**Où va-t-elle ?** (Where is she going?)

**Why:** When a verb ending in a vowel is put after the subject in a question, with *il*, *elle* or *on*, add **-t-** between them. The -t- joins the two vowels so they flow smoothly. Your word order (*où* + verb + subject) is right, so you only missed the -t-.

This is a real grammar mistake, not a typo, so I saved it to the notebook under **A1-2.7 (Three ways to ask a question)**. This is the first time it's been logged, so it will come back for review tomorrow.

I can't see your level yet because it hasn't been tested, so I'm keeping my French simple.

**Ton tour :** Écris une question avec *aller* et *il*, par exemple « Où va-t-il ? ». Change *il* for another subject if you like.

## Numbers

- input_tokens: 105732
- output_tokens: 1807
- seconds: 13.5
- cost_usd: 0.00329
- wall_seconds: 17.8
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
