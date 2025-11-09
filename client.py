from fastmcp import Client
from fastmcp.client.transports import StreamableHttpTransport

client = Client(StreamableHttpTransport("http://localhost:8000/simple-mcp/mcp"))

async def test():
    try:
        async with client:
            result = await client.list_tools()
            if not result:
                print("No tools available for this user.")
            for tool in result:
                print(tool.name)
    except Exception as e:
        print(f"Failed to list tools: {e}")

if __name__ == "__main__":
    import asyncio
    asyncio.run(test())