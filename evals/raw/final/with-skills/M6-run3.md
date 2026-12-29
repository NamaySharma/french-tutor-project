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

**Yes, it's correct.** « Où va-elle ? » means "Where is she going?"

The structure is question word + verb + subject pronoun, with the pronoun placed after the verb and joined by a hyphen. This is the standard inversion for asking a question with a pronoun. The same pattern works for other pronouns, for example « Où habite-il ? » (Where does he live?).

Your level isn't tested yet, so I'm keeping the French simple. Nothing needs fixing, so I haven't saved anything to the notebook.

**Your turn:** write one question using the same pattern with « il » or « ils » and a different verb. For example, « Où ___-il ? »

## Numbers

- input_tokens: 50600
- output_tokens: 1243
- seconds: 8.2
- cost_usd: 0.00155
- wall_seconds: 12.0
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: FAIL (right correction in answer; notebook changed: [])
