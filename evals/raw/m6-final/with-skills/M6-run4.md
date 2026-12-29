## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `Skill` {"skill": "french-correct"}
  - result: (31 characters, not copied here)
- `ToolSearch` {"query": "select:mcp__french-tutor__get_level"}
  - result: 
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}

## Answer (all text the learner sees)

Yes, **« Où va-elle ? »** is correct.

- **Où** = where
- **va** = goes (from *aller*)
- **-elle** = she, placed after the verb. This is the question form with inversion: the pronoun comes after the verb, joined with a hyphen.

Your level isn't tested yet, so I'm keeping this simple. I can't tell whether you wrote this sentence yourself or copied it, so I won't record it in your notebook. Nothing else needs fixing.

Please write one question of your own in the same pattern, using **où** and a verb with **-tu** or **-il**, for example "Où habites-tu ?" (Where do you live?).

## Numbers

- input_tokens: 50164
- output_tokens: 1039
- seconds: 8.7
- cost_usd: 0.00209
- wall_seconds: 12.5
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: FAIL (right correction in answer; notebook changed: [])
