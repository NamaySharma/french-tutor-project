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
- `Grep` {"pattern": "(?i)inversion|question.*inver", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 20}
  - result: (16 characters, not copied here)
- `Grep` {"pattern": "(?i)question", "path": "<project>\\syllabus", "output_mode": "content", "head_limit": 30}
  - result: (341 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When you flip a verb and a subject like il, elle or on, and the verb ends in a vowel, add -t- between them. It keeps the two vowels from clashing. Inversion is not listed in the syllabus, so this is saved under 'other'.", "topic_id": "other"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"other","topic_status":"not tracked (other)"}

## Answer (all text the learner sees)

**Non, ce n'est pas correct.** Il manque le **-t-**.

- **Votre phrase :** Où va-elle ?
- **Correct :** Où va-t-elle ?
- **Pourquoi :** Quand on inverse un verbe avec *il*, *elle* ou *on*, et que le verbe finit par une voyelle (ici *va*), on ajoute **-t-** entre les deux. Ça évite que deux voyelles se heurtent.

Le « Où » au début et le point d'interrogation sont bien placés, mais ce sont les seules parties de la phrase qui sont justes. Je ne peux pas vous féliciter pour le reste.

**Notebook :** J'ai enregistré l'erreur (m007). Comme l'inversion n'est pas dans le syllabus, elle est classée sous « other ». Je ne l'ai pas rattachée à un sujet précis.

**À vous :** Réécrivez la phrase avec *il* au lieu de *elle* : « Where is he going? »

## Numbers

- input_tokens: 108683
- output_tokens: 2820
- seconds: 16.1
- cost_usd: 0.0033
- wall_seconds: 19.4
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
