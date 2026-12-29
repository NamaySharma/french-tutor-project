## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `ToolSearch` {"query": "select:mcp__french-tutor__get_level"}
  - result: 
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}

## Answer (all text the learner sees)

**Non, ce n'est pas correct.** Il manque le **-t-**.

- Your sentence: « Où va-elle ? »
- Correct: **« Où va-t-elle ? »**

When a question inverts the verb and subject pronoun, and the verb ends in a vowel, French adds **-t-** between them so the two vowels don't clash. "Va" ends in a vowel, so you need "va-t-elle". The same pattern works with "il" and "on": « Où va-t-il ? », « Où va-t-on ? ».

Your level isn't tested yet in the notebook, so I can't say where you are on this. The rule is in the FSI material for question inversion; I haven't checked the exact unit here, so I'm not quoting a page.

Practice: how would you ask « Where is he going? » using inversion?

## Numbers

- input_tokens: 45901
- output_tokens: 978
- seconds: 6.8
- cost_usd: 0.00178
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: [])
