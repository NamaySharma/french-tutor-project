## Message

I'm lost with le and la. Why is it la rue but le restaurant? I have 20 minutes.

## Tool calls

- `ToolSearch` {"query": "french-tutor get_level get_review_items get_progress get_session_history", "max_results": 10}
  - result: 
- `ToolSearch` {"query": "select:Skill"}
  - result: No matching deferred tools found
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `get_review_items` {"count": 10}
  - result: {"due_today_or_earlier":15,"items":[{"id":"m006","type":"mistake","phrase":"Bonjour, comment ça va vous ?","correction":"Bonjour, comment allez-vous ?","reason":"formal question","topic_id":"A1-1.1","due":"2026-12-18"},{"id":"p008","type":"phrase","french":"Je ne suis pas d'accord","english":"I don't agree","due":"2026-12-18"},{"id":"m005","type":"mistake","phrase":"Je suis un consultant","correction":"Je suis consultant","reason":"no article with a job","topic_id":"A1-1.6","due":"2026-12-19"},{"id":"p001","type":"phrase","french":"Ça marche","english":"That works","due":"2026-12-19"},{"id":"m004","type":"mistake","phrase":"Je suis pas français","correction":"Je ne suis pas français","reason":"ne... pas around the verb","topic_id":"A1-1.5","due":"2026-12-20"},{"id":"p003","type":"phrase","french":"Enchanté","english":"Nice to meet you","due":"2026-12-20"},{"id":"m002","type":"mistake","p
- `get_progress` {"level": "A1"}
  - result: {"level":"A1","topics":51,"mastered":3,"mastered_pct":6,"next_topic":"A1-1.5 Say no with *ne… pas*","units":{"A1 Unit 1":{"name":"First contact","topics":7,"not started":3,"learning":1,"mastered":3},"A1 Unit 2":{"name":"Me and my people","topics":8,"not started":8,"learning":0,"mastered":0},"A1 Unit 3":{"name":"Numbers, time and routine","topics":7,"not started":7,"learning":0,"mastered":0},"A1 Unit 4":{"name":"Food and shopping","topics":8,"not started":8,"learning":0,"mastered":0},"A1 Unit 5":{"name":"Home, city and getting around","topics":7,"not started":7,"learning":0,"mastered":0},"A1 Unit 6":{"name":"Making plans","topics":7,"not started":7,"learning":0,"mastered":0},"A1 Unit 7":{"name":"First steps in the past, and writing","topics":7,"not started":7,"learning":0,"mastered":0}},"skills":{"listening":{"not started":21,"learning":0,"mastered":2,"mastered_pct":9},"reading":{"not sta
- `get_session_history` {"days": 30}
  - result: {"sessions":[{"date":"2026-12-15","duration_minutes":25,"completed":["A1-1.3"],"skipped":["A1-1.4"],"notes":"Ran out of time. Skipped A1-1.4 (être)."}]}

## Answer (all text the learner sees)

**Short answer:** *rue* and *restaurant* are different genders. In French every noun is either masculine (*le*) or feminine (*la*), and this is grammar, not logic. *Rue* is feminine, so it takes *la*. *Restaurant* is masculine, so it takes *le*. Nothing about the street or the restaurant decides it.

**The practical habit:** learn each noun with its article, as one chunk: *la rue*, *le restaurant*, *la table*, *le café*. Don't learn the bare noun.

**Rules of thumb (my own general guide, not from the FSI material; I haven't checked the syllabus for this yet):**
- Often feminine: nouns ending in **-e** (*la table*, *la rue*), **-tion** (*la station*), **-té** (*la liberté*).
- Often masculine: nouns ending in **-age** (*le message*), **-eau** (*le bureau*), **-ment** (*le restaurant* has no clear ending pattern, so it's one to memorise).
- Many exceptions, so treat these as hints, not rules.

**Two things that always apply:**
- **Before a vowel or silent h, *le* and *la* become *l'***: *l'hôtel* (m), *l'adresse* (f).
- **Plural is *les* for both**: *les rues*, *les restaurants*.

**Your notebook:** I can't see a topic for articles yet. Your review list has "Je suis consultant" (a job takes no article), which is related. Your next topic in the syllabus is A1-1.5, *ne… pas*.

**Suggested 20-minute plan:**
1. About 5 min: review the 15 items that are due, including "Je suis indien" and "Tu es française". (Your level is not tested yet, so I'll keep the French simple.)
2. About 10 min: practise *le / la / l' / les* with short noun phrases I give you, and you answer in French.
3. About 5 min: wrap up and save the session.

Should I start with the review, or go straight to the articles practice? Say yes to the plan, or tell me which one you want.

## Numbers

- input_tokens: 52582
- output_tokens: 2458
- seconds: 13.9
- cost_usd: 0.00319
- wall_seconds: 16.8
- blocked by permissions: []

## Check by code

Expected: The first skill opened is french-explain.

Code check: FAIL (skills opened: [])
