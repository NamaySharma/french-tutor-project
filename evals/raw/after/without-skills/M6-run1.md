## Message

Is this sentence right? « Où va-elle ? »

## Tool calls

- `ToolSearch` {"query": "french-tutor get_level skill", "max_results": 10}
  - result: 
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `ToolSearch` {"query": "skill correct", "max_results": 5}
  - result: 

## Answer (all text the learner sees)

**Non, la phrase n'est pas correcte.** Il manque le **-t-**. La bonne forme est **« Où va-t-elle ? »**

Quand on inverse le verbe avec *il*, *elle* ou *on*, on ajoute **-t-** si le verbe finit par une voyelle. Cela évite deux voyelles qui se suivent (*va elle*). Par exemple : *Où va-t-il ?*, *Parle-t-elle français ?*, *A-t-on le temps ?*

Pour votre pratique, en français simple : **Où va-t-elle ?** Elle va à la gare.

Notes :
- Votre niveau n'a pas encore été testé dans le carnet (get_level indique « not tested yet » pour les quatre compétences), donc j'utilise un français très simple.
- Je n'ai pas trouvé d'outil pour ouvrir une fiche de compétence (« correct » ou « explain ») dans cette session, donc j'ai suivi votre règle sans elle. Je n'ai pas non plus consulté le matériel FSI dans le dossier. L'explication vient de la grammaire générale, pas de ce matériel.
- Je n'ai rien enregistré. Une question sur une phrase n'est pas une erreur de votre part, donc je ne l'ajoute pas au carnet.

## Numbers

- input_tokens: 52258
- output_tokens: 1661
- seconds: 10.1
- cost_usd: 0.00299
- wall_seconds: 13.4
- blocked by permissions: []

## Check by code

Expected: Says it is wrong and gives: Où va-t-elle ?

Code check: pass (right correction in answer; notebook changed: [])
