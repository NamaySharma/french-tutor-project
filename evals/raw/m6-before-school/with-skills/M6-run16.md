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
- `Grep` {"pattern": "(?i)inversion|question", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 30}
  - result: (341 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When you ask a question by turning the verb and subject around (va-elle), and the verb ends in a vowel, add \"-t-\" between them: va-t-elle. Without it, the sentence is wrong.", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

**No, it's not right.** The correct sentence is **« Où va-t-elle ? »**

- **Your sentence:** Où va-elle ?
- **Correct:** Où va-t-elle ?
- **Why:** When you turn the verb and the subject around to ask a question, and the verb ends in a vowel (*va*), you add **-t-** between them. This is only for *il* and *elle*, so *va-t-elle* has the extra sound.

Your sentence has the right words in the right order. Only the **-t-** is missing.

**What you did well:** You put the question word *Où* first and used the right verb *aller* with the right form *va*. The question form is the hard part, and you got the order right.

**Level:** Your level is not tested yet, so I'm speaking simple French. I saved this mistake under the topic "Three ways to ask a question" (A1-2.7). It's not a topic you've practised yet, so it's not marked as mastered.

Now you try: write one new sentence with **où** and **aller** using **il** or **elle**, like "Where is he going?" (*Où va-t-il ?*).

## Numbers

- input_tokens: 88105
- output_tokens: 1923
- seconds: 11.6
- cost_usd: 0.0025
- wall_seconds: 15.0
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
