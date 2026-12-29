## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `Skill` {"skill": "french-correct", "args": "Is this sentence right? « Où va-elle ? »"}
  - result: (31 characters, not copied here)
- `ToolSearch` {"query": "select:mcp__french-tutor__get_level"}
  - result: 
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}

## Answer (all text the learner sees)

Your sentence is **correct**: « Où va-elle ? » is a proper question. Question word first, then the verb, then the subject pronoun joined by a hyphen. The verb *aller* in the present tense is *va* for *il/elle*, so *va-elle* means "does she go."

Your level is not tested yet, so I'm keeping my French simple. I haven't saved anything to your notebook, because you asked me to check a sentence rather than use one on your own.

Now a short task for you. Write one question in French with the same pattern (question word, verb, pronoun with a hyphen). For example: *Où habite-il ?* You can use *tu*, *il* or *elle*.

## Numbers

- input_tokens: 50192
- output_tokens: 1042
- seconds: 7.0
- cost_usd: 0.00138
- wall_seconds: 11.0
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: FAIL (right correction in answer; notebook changed: [])
