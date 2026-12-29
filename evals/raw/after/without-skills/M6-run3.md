## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `ToolSearch` {"query": "french-tutor get_level skill correct", "max_results": 10}
  - result: 
- `ToolSearch` {"query": "select:mcp__french-tutor__get_level,Skill", "max_results": 5}
  - result: 
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `ToolSearch` {"query": "Skill correct french tutor skill", "max_results": 5}
  - result: 
- `Glob` {"pattern": "**/*correct*", "path": "<project>\\tutor"}
  - result: (14 characters, not copied here)

## Answer (all text the learner sees)

**Yes, the sentence is correct.** « Où va-elle ? » means "Where is she going?"

The structure is question word + verb + subject pronoun, joined with a hyphen: *où* + *va* + *-elle*. This is the standard inversion for questions in formal or written French. In everyday speech, people often say « Elle va où ? » instead.

Your level is not tested yet, so I'm keeping the French simple. I also could not open the "correct" skill file: no skill tool is available in this session, and I found no matching file in the tutor folder. This answer is based on standard grammar, not on the FSI material or the syllabus.

Try this one: « Où vont-ils ? » (Where are they going?)

## Numbers

- input_tokens: 91111
- output_tokens: 1173
- seconds: 8.6
- cost_usd: 0.00259
- wall_seconds: 12.3
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: FAIL (right correction in answer; notebook changed: [])
