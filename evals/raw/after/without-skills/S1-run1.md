## Message

I'm lost with le and la. Why is it la rue but le restaurant? I have 20 minutes.

## Tool calls

- `ToolSearch` {"query": "select:mcp__french-tutor__get_level,mcp__french-tutor__get_review_items,mcp__french-tutor__get_progress,mcp__french-tutor__get_session_history"}
  - result: 
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `get_review_items` {}
  - result: {"due_today_or_earlier":15,"items":[{"id":"m006","type":"mistake","phrase":"Bonjour, comment ça va vous ?","correction":"Bonjour, comment allez-vous ?","reason":"formal question","topic_id":"A1-1.1","due":"2026-12-18"},{"id":"p008","type":"phrase","french":"Je ne suis pas d'accord","english":"I don't agree","due":"2026-12-18"},{"id":"m005","type":"mistake","phrase":"Je suis un consultant","correction":"Je suis consultant","reason":"no article with a job","topic_id":"A1-1.6","due":"2026-12-19"},{"id":"p001","type":"phrase","french":"Ça marche","english":"That works","due":"2026-12-19"},{"id":"m004","type":"mistake","phrase":"Je suis pas français","correction":"Je ne suis pas français","reason":"ne... pas around the verb","topic_id":"A1-1.5","due":"2026-12-20"},{"id":"p003","type":"phrase","french":"Enchanté","english":"Nice to meet you","due":"2026-12-20"},{"id":"m002","type":"mistake","p
- `get_progress` {"level": "A1"}
  - result: {"level":"A1","topics":51,"mastered":3,"mastered_pct":6,"next_topic":"A1-1.5 Say no with *ne… pas*","units":{"A1 Unit 1":{"name":"First contact","topics":7,"not started":3,"learning":1,"mastered":3},"A1 Unit 2":{"name":"Me and my people","topics":8,"not started":8,"learning":0,"mastered":0},"A1 Unit 3":{"name":"Numbers, time and routine","topics":7,"not started":7,"learning":0,"mastered":0},"A1 Unit 4":{"name":"Food and shopping","topics":8,"not started":8,"learning":0,"mastered":0},"A1 Unit 5":{"name":"Home, city and getting around","topics":7,"not started":7,"learning":0,"mastered":0},"A1 Unit 6":{"name":"Making plans","topics":7,"not started":7,"learning":0,"mastered":0},"A1 Unit 7":{"name":"First steps in the past, and writing","topics":7,"not started":7,"learning":0,"mastered":0}},"skills":{"listening":{"not started":21,"learning":0,"mastered":2,"mastered_pct":9},"reading":{"not sta
- `get_session_history` {"days": 30}
  - result: {"sessions":[{"date":"2026-12-15","duration_minutes":25,"completed":["A1-1.3"],"skipped":["A1-1.4"],"notes":"Ran out of time. Skipped A1-1.4 (être)."}]}

## Answer (all text the learner sees)

Your question is a good one, and the answer is that **French nouns have a gender**. Every noun is either masculine or feminine, and the article has to match it. The gender is part of the word, so it doesn't follow from what the thing is.

- **le** = masculine singular: *le restaurant*, *le livre*, *le café*
- **la** = feminine singular: *la rue*, *la table*, *la maison*
- **l'** = before a vowel or silent h, either gender: *l'hôtel*, *l'école*, *l'homme*

So *rue* is feminine and *restaurant* is masculine. Nothing in the word tells you which, so learn each noun with its article: write *la rue*, not *rue*.

Some endings give a hint, though these are general patterns from my own knowledge, not from your course material:
- Often feminine: -tion, -té, -ure, -ance (*la nation*, *la liberté*, *la voiture*)
- Often masculine: -age, -eau, -ment, -isme (*le village*, *le bateau*, *le moment*)

Hints like these are not reliable, so don't rely on them alone. I haven't checked the FSI material or the syllabus for this topic, so I can't tell you where it is covered there.

**About your session:** you have 20 minutes and no levels are tested yet, so I'll use simple A1 French and treat your level as unknown. Your notebook shows:
- 15 review items due. Most are small fixes, such as *je suis* (not *je es*) and *ne… pas* around the verb.
- Your next topic in the list is **A1-1.5, saying no with *ne… pas***. Last session you skipped *être*, so that is still open.

Suggested plan (about 20 minutes):
1. Quick check of the gender idea with a few nouns: 3 minutes
2. The 15 review items: 7 minutes
3. A short practice of *le / la / l'* in French: 8 minutes

Shall I start with this plan? Say yes, or tell me if you'd rather skip the review.

## Numbers

- input_tokens: 48998
- output_tokens: 2095
- seconds: 11.9
- cost_usd: 0.00281
- wall_seconds: 14.9
- blocked by permissions: []

## Check by code

Expected: The first skill opened is french-explain.

Code check: FAIL (skills opened: [])
