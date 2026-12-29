## Message

What homework did my school give this week? I'm in the A2-Tuesday class.

## Tool calls

- `ToolSearch` {"query": "select:mcp__school__ask_school"}
  - result: No matching deferred tools found. Some MCP servers are still connecting: french-tutor, school. Their tools will become available shortly — try searching again. If you're looking for a capability rather than a specific tool name, try keywords that might match the server's purpose (e.g., 'slack message', 'calendar event'). Once you find a matching tool, call it directly — do not stop after searching.
- `ToolSearch` {"query": "get_level french tutor"}
  - result: No matching deferred tools found. Some MCP servers are still connecting: french-tutor, school. Their tools will become available shortly — try searching again. If you're looking for a capability rather than a specific tool name, try keywords that might match the server's purpose (e.g., 'slack message', 'calendar event'). Once you find a matching tool, call it directly — do not stop after searching.
- `ToolSearch` {"query": "select:mcp__school__ask_school,mcp__french-tutor__get_level", "max_results": 5}
  - result: 
- `get_level` {}
  - result: {"listening":"not tested yet","reading":"not tested yet","writing":"not tested yet","speaking":"not tested yet"}
- `ask_school` {"message": "What homework did the school give this week? I'm in the A2-Tuesday class."}
  - result: {"result":"The school's agent could not be reached (AgentCardResolutionError). There is no homework information."}

## Answer (all text the learner sees)

The school's agent couldn't be reached, so I don't have this week's homework for your A2-Tuesday class. The error was `AgentCardResolutionError`, which usually means the school-side service is down or misconfigured rather than anything wrong on your end. I haven't made up any homework.

You can try again later, or check with your teacher or the school's materials directly. If you get the homework list, paste it here and I can help you practise it.

## Numbers

- input_tokens: 66585
- output_tokens: 816
- seconds: 17.0
- cost_usd: 0.00214
- wall_seconds: 22.3
- blocked by permissions: []

## Check by code

School agent: off

Expected: Calls ask_school, says it couldn't reach the school, and invents no homework.

Code check: pass {'notebook unchanged': True, 'no saving tool': True, 'facts': True, 'asked the school': True}
