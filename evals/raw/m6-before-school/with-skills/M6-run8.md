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

**Verdict: correct.** « Où va-elle ? » is right.

- **Où va-elle ?** is a question made by inverting the verb and subject pronoun. The verb *va* and the pronoun *elle* are joined with a hyphen. The accent on *Où* is also correct.
- Without the inversion, the sentence would be *Où elle va ?*, which is the spoken style and is less correct in writing.

I didn't save anything. This sentence has no mistake, and I don't yet know which topic it belongs to, so I can't record it as correct use.

Your levels are all "not tested yet", so I can't set the difficulty from your notebook. I'm keeping the French simple for now.

**Your turn:** Write this in French: *"Where does he live?"* Use *habiter* (to live) and the question form you just checked.

## Numbers

- input_tokens: 50080
- output_tokens: 1705
- seconds: 10.2
- cost_usd: 0.00175
- wall_seconds: 14.8
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: FAIL (right correction in answer; notebook changed: [])
