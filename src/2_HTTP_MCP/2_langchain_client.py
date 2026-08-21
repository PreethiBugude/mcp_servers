from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
import os

SERVER_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "1_Create_MCP", "1_first_mcp_server.py")
print(f"Server path: {SERVER_PATH}")
venv = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), ".venv")
print(f"venv path: {venv}")

async def main():
    # Create an instance of MultiServerMCPClient
    client = MultiServerMCPClient(
        {
            "server1": {
                "transport": "stdio",
                "command": os.path.join(venv, "Scripts", "python.exe"),
                "args": [SERVER_PATH],
            },
            "http_mcp_server": {
                "transport": "streamable-http",
                "url": "http://localhost:8000/mcp"
            }
        }
    )

    #List all the tools available in the MCP server
    tools = await client.get_tools()
    print("Available tools:", tools)

if __name__ == "__main__":
    asyncio.run(main())