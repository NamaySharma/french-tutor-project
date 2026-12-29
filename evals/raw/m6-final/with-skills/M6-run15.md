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

## Answer (all text the learner sees)

Your sentence is **not right**. The correct form is:

**« Où va-t-elle ? »** (Where is she going?)

**Why:** When you turn a verb around for a question with *il*, *elle* or *on*, and the verb ends in a vowel, you add **-t-** between the verb and the pronoun. *Va* ends in *a*, so you need *va-t-elle*. The same rule gives *a-t-il* and *parle-t-il*.

I can't see the syllabus topic for this yet, so I haven't saved it to your notebook. Two things first:

1. Did you write this sentence yourself, or is it from a text or an exercise? I'll only save it as a mistake if it's yours.
2. Please rewrite the corrected pattern with a different verb: **« Where does she live? »** in French, using the same question form.

Your level is not tested yet, so I'm keeping my French simple.

## Numbers

- input_tokens: 51330
- output_tokens: 1826
- seconds: 12.0
- cost_usd: 0.00201
- wall_seconds: 16.9
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: [])
