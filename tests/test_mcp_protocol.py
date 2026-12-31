"""Actual local stdio JSON-RPC client integration, no remote server."""
import importlib.util
import json
from pathlib import Path
import sys
import unittest

@unittest.skipUnless(importlib.util.find_spec("mcp"),"Install pinned Tier 3 extras for MCP SDK integration")
class ProtocolTest(unittest.IsolatedAsyncioTestCase):
    async def test_stdio_fixture(self):
        from mcp import ClientSession,StdioServerParameters
        from mcp.client.stdio import stdio_client
        script=Path(__file__).resolve().parents[1]/"evals/files/mock_mcp.py"
        async with stdio_client(StdioServerParameters(command=sys.executable,args=[str(script)])) as (read,write):
            async with ClientSession(read,write) as session:
                init=(await session.initialize()).model_dump(by_alias=True)
                self.assertEqual(init["serverInfo"]["name"],"tour-de-castles-lab")
                tools=await session.list_tools()
                self.assertIn("search_places",[t.name for t in tools.tools])
                response=(await session.call_tool("search_places",{"query":"Xàtiva"})).model_dump(by_alias=True)
                self.assertFalse(response["isError"])
                self.assertEqual(json.loads(response["content"][0]["text"])["results"][0]["id"],"lab-xativa")
                refusal=(await session.call_tool("save_plan",{})).model_dump(by_alias=True)
                self.assertTrue(refusal["isError"])
