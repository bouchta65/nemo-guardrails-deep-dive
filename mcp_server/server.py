from mcp.server.fastmcp import FastMCP
from .tools import get_time, add, countwords
mcp_server = FastMCP("MCP SERVER")

mcp_server.add_tool(get_time)
mcp_server.add_tool(add)
mcp_server.add_tool(countwords)

if __name__ == "__main__":
    mcp_server.run()