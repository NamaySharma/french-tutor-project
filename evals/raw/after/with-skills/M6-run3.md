## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `Skill` {"skill": "french-correct"}
  - result: (31 characters, not copied here)
- `ToolSearch` {"query": "select:mcp__french-tutor__log_mistake"}
  - result: 
- `Grep` {"pattern": "(?i)inversion|va-t-il|question", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 30}
  - result: (341 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When a question is made by swapping the verb and a subject pronoun (il, elle, on) and the verb ends in a vowel, add -t- between them: va-t-elle, parle-t-il.", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

No, it's not quite right. The correct form is **« Où va-t-elle ? »**

- **Your sentence:** Où va-elle ?
- **Correct:** Où va-t-elle ?
- **Why:** When you make a question by putting the verb before a subject pronoun (il, elle, on), and the verb ends in a vowel, add a **-t-** between them so the two vowels don't clash. So: *va-t-elle*, *parle-t-il*, *habite-t-on*.

**What went well:** "Où" is the right question word here, and "va" is the right form of *aller* for "she goes." The only thing missing is the -t-.

I saved this as a mistake (m007) under the question-forms topic, A1-2.7. It's the closest topic in the syllabus. The syllabus doesn't name this inversion rule itself, so tell me if you'd rather it went under a different topic.

Your level isn't tested yet, so I'm speaking simple French and English.

Now you rewrite one. Try: **« Où habite-t-il ? »** is given as the model, so write a new one: *Where is he going?* (Use *aller*.)

## Numbers

- input_tokens: 87836
- output_tokens: 2111
- seconds: 12.8
- cost_usd: 0.00255
- wall_seconds: 16.0
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
