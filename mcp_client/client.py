import sys
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    sarver_param = StdioServerParameters(
        command=sys.executable,
        args=["-m","mcp_server.server"]
    )
    async with stdio_client(sarver_param) as streams:
        async with ClientSession(*streams) as session:
            await session.initialize()
            tools = await session.list_tools()
            for tool in tools.tools:
                print(tool.name)
            
            result = await session.call_tool("get_time",{})
            print(result.content)

if __name__ == "__main__":
    asyncio.run(main())


    
