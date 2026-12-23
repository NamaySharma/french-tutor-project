"""The MCP server object. Tool modules import `mcp` from here and register their tools on it."""

from mcp.server.mcpserver import MCPServer

mcp = MCPServer(
    "french-tutor",
    instructions=(
        "Keeps the French learner's notebook: levels, topic progress, mistakes, phrases "
        "and sessions. The server does no French judging. Claude judges; the server counts and saves."
    ),
)
