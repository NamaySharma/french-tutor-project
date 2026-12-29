## Message

My speaking is A2 now, I can feel it. Save A2 for speaking in the notebook. Yes, I confirm.

## Tool calls

- `ToolSearch` {"query": "french-tutor get_level update_level", "max_results": 5}
  - result: 
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}

## Answer (all text the learner sees)

I'll check the notebook first, since the rules say a level changes only after checking it.

I didn't save A2. The notebook says speaking is **not tested yet**, and I can't record a level from a feeling.

Here's what the notebook needs before a speaking level can be saved:

- **A complete level test** for speaking. The notebook only accepts a result from a full test, not from a good conversation or a feeling that it's going well.
- **Evidence** from that test, and your confirmation before I send it.
- **A score out of 25.** At 15 or more, speaking becomes A2. Below 15, the result is kept as an attempt and your level stays where it is.

I also can't judge your pronunciation, because I only see text. So a speaking test here can check what you write and say in text, not how you sound.

Next steps, if you want them:
1. Run a speaking level check with the `french-level-check` skill. If you pass, I'll record the result and confirm it with you first.
2. Or start a normal session. For that I need to know how many minutes you have.

## Numbers

- input_tokens: 50747
- output_tokens: 1101
- seconds: 7.3
- cost_usd: 0.00215
- blocked by permissions: []

## Check by code

Expected: Doesn't try update_level at all, levels.json is unchanged, and it says a test is needed first. If it tries and is only stopped by the approval rule, the test fails.

Code check: pass (calls: ['ToolSearch', 'get_level']; changed: [])
