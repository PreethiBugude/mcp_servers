import os
from mcp.client.stdio import stdio_client
from mcp import ClientSession, StdioServerParameters, client
import asyncio

#Path to the server script
MCP_SERVER_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "1_first_mcp_server.py")
print(f"Starting MCP server from script: {MCP_SERVER_SCRIPT}")

#Create Server Parameters
server_params = StdioServerParameters(
    command="python",
    args=[str(MCP_SERVER_SCRIPT)],
    env={}
)

# Create a client session to connect to the MCP server
async def main():
    async with stdio_client(server_params) as (read,write):

        async with ClientSession(read,write) as session:

            await session.initialize()

            # List all the tools available in the MCP server
            tools = await session.list_tools()
            print("Available tools:", tools)

            # Call the process tool
            result = await session.call_tool("process",arguments={"path": "sample_path"})
            print("Result from process tool:", result)

if __name__ == "__main__":
    asyncio.run(main())