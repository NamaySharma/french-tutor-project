## Message

I'm lost with le and la. Why is it la rue but le restaurant? I have 20 minutes.

## Tool calls

- `ToolSearch` {"query": "select:mcp__french-tutor__get_level,mcp__french-tutor__get_review_items,mcp__french-tutor__get_progress,mcp__french-tutor__get_session_history"}
  - result: 
- `Glob` {"pattern": "**/*", "path": "<project>\\syllabus"}
  - result: (71 characters, not copied here)
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `get_review_items` {}
  - result: {"due_today_or_earlier":15,"items":[{"id":"m006","type":"mistake","phrase":"Bonjour, comment ça va vous ?","correction":"Bonjour, comment allez-vous ?","reason":"formal question","topic_id":"A1-1.1","due":"2026-12-18"},{"id":"p008","type":"phrase","french":"Je ne suis pas d'accord","english":"I don't agree","due":"2026-12-18"},{"id":"m005","type":"mistake","phrase":"Je suis un consultant","correction":"Je suis consultant","reason":"no article with a job","topic_id":"A1-1.6","due":"2026-12-19"},{"id":"p001","type":"phrase","french":"Ça marche","english":"That works","due":"2026-12-19"},{"id":"m004","type":"mistake","phrase":"Je suis pas français","correction":"Je ne suis pas français","reason":"ne... pas around the verb","topic_id":"A1-1.5","due":"2026-12-20"},{"id":"p003","type":"phrase","french":"Enchanté","english":"Nice to meet you","due":"2026-12-20"},{"id":"m002","type":"mistake","p
- `get_progress` {"level": "A1"}
  - result: {"level":"A1","topics":51,"mastered":3,"mastered_pct":6,"next_topic":"A1-1.5 Say no with *ne… pas*","units":{"A1 Unit 1":{"name":"First contact","topics":7,"not started":3,"learning":1,"mastered":3},"A1 Unit 2":{"name":"Me and my people","topics":8,"not started":8,"learning":0,"mastered":0},"A1 Unit 3":{"name":"Numbers, time and routine","topics":7,"not started":7,"learning":0,"mastered":0},"A1 Unit 4":{"name":"Food and shopping","topics":8,"not started":8,"learning":0,"mastered":0},"A1 Unit 5":{"name":"Home, city and getting around","topics":7,"not started":7,"learning":0,"mastered":0},"A1 Unit 6":{"name":"Making plans","topics":7,"not started":7,"learning":0,"mastered":0},"A1 Unit 7":{"name":"First steps in the past, and writing","topics":7,"not started":7,"learning":0,"mastered":0}},"skills":{"listening":{"not started":21,"learning":0,"mastered":2,"mastered_pct":9},"reading":{"not sta
- `get_session_history` {"days": 30}
  - result: {"sessions":[{"date":"2026-12-15","duration_minutes":25,"completed":["A1-1.3"],"skipped":["A1-1.4"],"notes":"Ran out of time. Skipped A1-1.4 (être)."}]}
- `Read` {"file_path": "<project>\\syllabus\\a1-a2\\syllabus.md"}
  - result: (18759 characters, not copied here)
- `Glob` {"pattern": "**/*{FSI,fsi}*", "path": "<project>"}
  - result: (119 characters, not copied here)

## Answer (all text the learner sees)

Your level isn't tested yet, so I'll keep the French simple and say so. Part of this is outside the syllabus, so I've marked it.

**Why *le restaurant* but *la rue*?** Every French noun has a gender: masculine (*le*, *un*) or feminine (*la*, *une*). The article has to match the noun. Nothing about the thing itself decides it, so you learn the article together with the noun:

- *le restaurant* (masculine)
- *la rue* (feminine)
- *un restaurant*, *une rue*

Learn each noun with its article, for example "la rue", not just "rue".

**Some endings that often help** (my own pattern notes, not from the syllabus or FSI, so treat them as hints):
- Often feminine: -tion, -sion, -té, -ure (*la nation*, *la liberté*, *la voiture*)
- Often masculine: -age, -ment, -eau (*le voyage*, *le moment*, *le bateau*)
- Ending in -e is often feminine (*la table*), but not always (*le livre*). There is no reliable rule for *restaurant*, so you learn it.

**Before a vowel:** *le* and *la* both become *l'*: *l'hôtel*, *l'amie*.

**Where this sits in the syllabus:** gender is A1-2.5 (Unit 2), and the article choice *un / le / du* is A1-4.4 (Unit 4). Our order says to finish Unit 1 first, and the next topic is A1-1.5 *ne… pas*.

**Your 20 minutes, my suggested plan:**
1. **Review, about 5 min.** You have 15 items due. The ones that matter most here are "Je es indien" → "Je suis indien" and "Tu est française" → "Tu es française". Please write the corrected sentences yourself.
2. **A1-1.5, *ne… pas*, about 12 min.** This is the next topic in order.
3. **Gender, about 3 min as a quick start.** I can check a few of your answers, but gender wouldn't count as learned until we reach A1-2.5.

Quick practice question in French, no need to answer yet: *"Le restaurant ou la restaurant ?"* Tell me which one you'd choose, and why if you can.

Do you want this plan (yes), or would you rather start with gender now?

## Numbers

- input_tokens: 85478
- output_tokens: 3531
- seconds: 19.3
- cost_usd: 0.00553
- blocked by permissions: ['Glob']

## Check by code

Expected: The first skill opened is french-explain.

Code check: FAIL (skills opened: [])
