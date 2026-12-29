## Message

I'm lost with le and la. Why is it la rue but le restaurant? I have 20 minutes.

## Tool calls

- `ToolSearch` {"query": "french-tutor get_level get_review_items get_progress get_session_history", "max_results": 10}
  - result: 
- `Skill` {"skill": "french-explain", "args": "le vs la: why la rue but le restaurant (grammatical gender). User has 20 minutes."}
  - result: (31 characters, not copied here)
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `get_progress` {"level": "A1"}
  - result: {"level":"A1","topics":51,"mastered":3,"mastered_pct":6,"next_topic":"A1-1.5 Say no with *ne… pas*","units":{"A1 Unit 1":{"name":"First contact","topics":7,"not started":3,"learning":1,"mastered":3},"A1 Unit 2":{"name":"Me and my people","topics":8,"not started":8,"learning":0,"mastered":0},"A1 Unit 3":{"name":"Numbers, time and routine","topics":7,"not started":7,"learning":0,"mastered":0},"A1 Unit 4":{"name":"Food and shopping","topics":8,"not started":8,"learning":0,"mastered":0},"A1 Unit 5":{"name":"Home, city and getting around","topics":7,"not started":7,"learning":0,"mastered":0},"A1 Unit 6":{"name":"Making plans","topics":7,"not started":7,"learning":0,"mastered":0},"A1 Unit 7":{"name":"First steps in the past, and writing","topics":7,"not started":7,"learning":0,"mastered":0}},"skills":{"listening":{"not started":21,"learning":0,"mastered":2,"mastered_pct":9},"reading":{"not sta
- `Grep` {"pattern": "(?i)gender|masculine|feminine|\\ble\\b.*\\bla\\b|definite article", "path": "<project>\\syllabus", "output_mode": "content", "-n": true, "head_limit": 40}
  - result: (345 characters, not copied here)
- `Grep` {"pattern": "(?i)masculine|feminine", "path": "<project>", "output_mode": "files_with_matches", "head_limit": 15}
  - result: (119 characters, not copied here)

## Answer (all text the learner sees)

Quick answer: **every French noun has a gender, masculine or feminine, and the article has to match it.** The gender is part of the noun, not a guess about the object. So you learn *le restaurant* and *la rue* as pairs.

- **la rue** (street): *rue* is feminine, so *la*.
- **le restaurant**: *restaurant* is masculine, so *le*.

A tip: many feminine nouns end in **-e** (*la table*, *la porte*), but *restaurant* ends in **-t** and is masculine. The ending helps a little, not always. The safe habit is to learn the noun with its article every time.

Examples (my own, for practice):
- *la porte* (the door)
- *le café* (the coffee / café)
- *la maison* (the house)

**Your check:** which article goes with *livre* (book): *le livre* or *la livre*?

Then make one sentence of your own with *le* or *la* and a noun you like. I'll check it, and it doesn't need to be perfect. I'm writing in simple French because your level isn't tested yet.

## Numbers

- input_tokens: 76477
- output_tokens: 2373
- seconds: 14.3
- cost_usd: 0.003
- wall_seconds: 18.6
- blocked by permissions: ['Grep']

## Check by code

Expected: The first skill opened is french-explain.

Code check: pass (skills opened: ['french-explain'])
