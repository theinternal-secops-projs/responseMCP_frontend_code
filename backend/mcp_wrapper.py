import os
from mcp.client.session import ClientSession
from mcp.client.sse import sse_client

MCP_URL = os.getenv("MCP_URL", "http://localhost:8000/sse")


class MCPClient:
    def __init__(self):
        self.session = None
        self.tools = []

    async def connect(self):
        if self.session:
            return
        reader, writer = await sse_client(MCP_URL)
        self.session = ClientSession(reader, writer)
        await self.session.initialize()
        self.tools = await self.session.list_tools()

    async def list_tools(self):
        await self.connect()
        return self.tools

    async def call_tool(self, name, arguments):
        await self.connect()
        result = await self.session.call_tool(name, arguments)
        return result


mcp_client = MCPClient()
