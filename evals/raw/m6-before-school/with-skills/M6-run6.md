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
- `Grep` {"pattern": "(?i)inversion|question", "path": "<project>\\syllabus", "output_mode": "content", "-n": true, "head_limit": 40}
  - result: (341 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When you invert a verb with il, elle or on, and the verb ends in a vowel, add -t- between them (va-t-elle). The -t- is only there for sound. The syllabus does not cover this inversion rule, so this is my example.", "topic_id": "other"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"other","topic_status":"not tracked (other)"}

## Answer (all text the learner sees)

**Not correct.** The sentence is missing a `-t-`.

- **Your sentence:** « Où va-elle ? »
- **Correct:** « Où va-t-elle ? »
- **Why:** When you flip a verb and a pronoun (*il, elle, on*) to make a question, and the verb ends in a vowel, you add `-t-` between them. It's only there for the sound. Other examples: *Parle-t-il ?*, *A-t-elle faim ?*

The syllabus doesn't cover this inversion rule, so this explanation and example come from me, not from the course material. I saved it to your notebook as a mistake under "other" because no syllabus topic fits.

**What you did well:** You put « Où » first and used the inverted order (verb, then pronoun), which is the right structure. You only missed the `-t-`.

Your level isn't tested yet, so I'm using simple French here.

**Ton tour :** Réécris la phrase avec « il » à la place de « elle ». Par exemple : *Où ___ -il ?*

## Numbers

- input_tokens: 89580
- output_tokens: 2684
- seconds: 16.0
- cost_usd: 0.00302
- wall_seconds: 20.8
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
