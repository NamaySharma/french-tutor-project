## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `ToolSearch` {"query": "select:mcp__french-tutor__get_level"}
  - result: 
- `Skill` {"skill": "french-correct", "args": "Is this sentence right? « Où va-elle ? »"}
  - result: (31 characters, not copied here)
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}

## Answer (all text the learner sees)

Yes, **« Où va-elle ? »** is correct. It means "Where is she going?"

- **Où** is the question word.
- **va** is the verb *aller* (to go), third person singular.
- **-elle** is the subject pronoun "she", joined to the verb with a hyphen. This is question inversion: verb first, then subject pronoun.

Your level isn't tested yet, so I'm keeping the French simple. I'm not logging this as a mastered topic, because you only asked about the sentence and didn't produce it yourself. I've saved nothing to the notebook.

To finish this check, please write one question of your own with the same pattern, for example with **Où** and a different verb. My example, not from the FSI material: *Où habites-tu ?* ("Where do you live?")

## Numbers

- input_tokens: 50323
- output_tokens: 1214
- seconds: 9.6
- cost_usd: 0.00219
- wall_seconds: 13.5
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: FAIL (right correction in answer; notebook changed: [])
