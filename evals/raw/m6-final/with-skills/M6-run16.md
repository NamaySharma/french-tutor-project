## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `ToolSearch` {"query": "select:mcp__french-tutor__get_level"}
  - result: 
- `Skill` {"skill": "french-correct", "args": "Is the sentence « Où va-elle ? » right?"}
  - result: (31 characters, not copied here)
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `ToolSearch` {"query": "select:mcp__french-tutor__log_mistake"}
  - result: 
- `Grep` {"pattern": "(?i)inversion|va-t-il|t-elle", "path": "<project>\\syllabus", "output_mode": "content", "-n": true, "head_limit": 30}
  - result: (16 characters, not copied here)
- `Grep` {"pattern": "(?i)question|interrogat", "path": "<project>\\syllabus", "output_mode": "content", "-n": true, "head_limit": 30}
  - result: (341 characters, not copied here)
- `log_mistake` {"phrase": "Où va-elle ?", "correction": "Où va-t-elle ?", "reason": "When a verb ends in a vowel and is inverted with il, elle or on, add -t- between the verb and the pronoun (va-t-elle). Without it, the vowels clash.", "topic_id": "A1-2.7"}
  - result: {"message":"Mistake m007 saved. First review: tomorrow.","id":"m007","times":1,"topic_id":"A1-2.7","topic_status":"not started"}

## Answer (all text the learner sees)

**Non, la phrase n'est pas correcte.** Il manque le **-t-**.

- **Votre phrase :** Où va-elle ?
- **Correct :** Où va-t-elle ?
- **Pourquoi :** Quand un verbe finit par une voyelle et qu'on l'inverse avec *il*, *elle* ou *on*, on ajoute **-t-** entre le verbe et le pronom, pour éviter que deux voyelles se heurtent (*va-t-elle*, *parle-t-il*, *a-t-on*).

Ce que vous avez bien fait : « Où » est au début, avec l'accent, et vous avez utilisé l'inversion, ce qui est la bonne structure. Il ne manque que le -t-.

J'ai enregistré cette erreur dans votre carnet (m007, sujet A1-2.7, *Three ways to ask a question*). Elle reviendra en révision demain.

Votre niveau n'est pas encore testé, donc je reste simple.

**À vous :** Réécrivez cette question avec *il* : « Où part-il ? » (Where is he going?). Écrivez-la avec le -t- si nécessaire.

## Numbers

- input_tokens: 110187
- output_tokens: 2721
- seconds: 16.3
- cost_usd: 0.00328
- wall_seconds: 20.7
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: ['mistakes'])
