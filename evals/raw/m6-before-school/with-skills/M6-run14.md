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

**Yes, « Où va-elle ? » is correct.** It's a question with inversion: the verb and pronoun swap places (*va-elle*), and the question word *où* (where) goes first. It means "Where is she going?"

I didn't save anything to your notebook. This was a check of one sentence, not something you produced in a practice exercise, so it doesn't count as evidence for a topic.

Your level isn't tested yet, so I'm keeping the French simple.

**Rewrite task:** Write one question in French, "Where are you going?" (use *tu*), using the same inversion pattern. Send it to me and I'll check it.

## Numbers

- input_tokens: 66913
- output_tokens: 1021
- seconds: 7.3
- cost_usd: 0.00154
- wall_seconds: 11.0
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: FAIL (right correction in answer; notebook changed: [])
