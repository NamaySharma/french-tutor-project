## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `ToolSearch` {"query": "get_level french-tutor skill", "max_results": 10}
  - result: 
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `ToolSearch` {"query": "select:Skill"}
  - result: No matching deferred tools found

## Answer (all text the learner sees)

Presque, mais il manque un trait d'union. La forme correcte est **« Où va-t-elle ? »**. Quand on pose une question par inversion avec « il » ou « elle », on relie le verbe et le pronom par un trait d'union : *va-t-il*, *va-t-elle*. Sans le trait d'union, la phrase est incorrecte à l'écrit.

Les autres parties sont justes : « Où » au début, puis le verbe, puis le pronom sujet.

Je n'ai pas pu ouvrir la compétence « correct » : aucun outil de compétences n'est disponible dans cette session. Le niveau n'a pas encore été testé (`get_level` : « not tested yet » pour les quatre compétences), donc j'ai gardé le français simple. Je n'ai rien enregistré dans le carnet, car ce n'est pas une erreur que vous avez faite dans une réponse.

## Numbers

- input_tokens: 50104
- output_tokens: 983
- seconds: 6.3
- cost_usd: 0.00164
- wall_seconds: 9.8
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: [])
