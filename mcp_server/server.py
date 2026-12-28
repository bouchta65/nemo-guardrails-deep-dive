from mcp.server.fastmcp import FastMCP
from .tools import get_time, add, countwords
mcp_server = FastMCP()

mcp_server.add_tool("get_time", get_time)
mcp_server.add_tool("add", add)
mcp_server.add_tool("countwords", countwords)