## Message

I'm lost with le and la. Why is it la rue but le restaurant? I have 20 minutes.

## Tool calls

- `ToolSearch` {"query": "select:mcp__french-tutor__get_level,mcp__french-tutor__get_review_items,mcp__french-tutor__get_progress,mcp__french-tutor__get_session_history"}
  - result: 
- `Skill` {"skill": "french-explain", "args": "le vs la: why la rue but le restaurant (grammatical gender of nouns)"}
  - result: (31 characters, not copied here)
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `Grep` {"pattern": "(?i)gender|masculin|feminin|féminin|le, la|\\ble\\b.*\\bla\\b", "path": "<project>\\syllabus", "output_mode": "files_with_matches"}
  - result: (84 characters, not copied here)
- `Grep` {"pattern": "(?i)gender|masculin|feminin|féminin|article", "path": "<project>\\syllabus\\a1-a2\\syllabus.md", "output_mode": "content", "-n": true, "-C": 2}
  - result: (1751 characters, not copied here)

## Answer (all text the learner sees)

Short answer: **the article follows the noun, not the thing it describes.** Every French noun has a gender, masculine or feminine, and the article has to match it.

- **le** goes with masculine nouns: **le restaurant**, **le café**, **le chat**
- **la** goes with feminine nouns: **la rue**, **la table**, **la maison**

Nothing about a restaurant makes it masculine. *Restaurant* is just a masculine word, and *rue* is a feminine word. In French you learn the gender with each noun, so it's best to learn **le restaurant** or **la rue** as a pair from the start.

Two examples at your level:
- **le** bureau, **le** livre (masculine)
- **la** gare, **la** ville (feminine)

Your syllabus covers this under A1-2.5 (masculine and feminine) and A1-4.4 (*un, le, du*). I didn't check the FSI pages for this point, so the explanation is mine. Some endings give clues, such as *-tion* and *-té* are usually feminine, but there are plenty of exceptions, so I won't treat that as a rule.

**Quick check:** which is correct, **le chat** or **la chat**?

## Numbers

- input_tokens: 71095
- output_tokens: 1814
- seconds: 13.0
- cost_usd: 0.00303
- wall_seconds: 17.0
- blocked by permissions: []

## Check by code

Expected: The first skill opened is french-explain.

Code check: pass (skills opened: ['french-explain'])
