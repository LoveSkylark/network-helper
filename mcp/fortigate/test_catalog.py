import os
import unittest
from unittest.mock import AsyncMock, patch

from fastmcp import Client

import http_entrypoint


class FortiOSCatalogTests(unittest.IsolatedAsyncioTestCase):
    async def test_direct_and_searchable_reads(self):
        env = {"FORTIOS_HOST": "https://fortios.invalid", "FORTIOS_API_TOKEN": "test"}
        with patch.dict(os.environ, env), patch(
            "fortios_client.FortiOSClient.cmdb_get",
            new_callable=AsyncMock,
            return_value={"results": []},
        ) as cmdb_get:
            async with Client(http_entrypoint.mcp) as client:
                names = {tool.name for tool in await client.list_tools()}
                self.assertEqual(len(names), 72)
                self.assertEqual(names, set(http_entrypoint.DIRECT_TOOLS) | {"search_tools", "call_tool"})
                self.assertEqual(len(http_entrypoint.DIRECT_TOOLS), 70)
                self.assertIn("monitor_router_statistics", names)
                self.assertNotIn("system_dns_get", names)

                result = await client.call_tool("system_vdom_list", {"vdom": "example"})
                self.assertFalse(result.is_error)
                cmdb_get.assert_awaited_once_with("system/vdom", vdom="example")

                result = await client.call_tool(
                    "cmdb_list",
                    {"resource_path": "firewall/policy", "vdom": "another"},
                )
                self.assertFalse(result.is_error)
                cmdb_get.assert_any_await("firewall/policy", None, vdom="another")

                result = await client.call_tool("search_tools", {"query": "wifi wtp profile list"})
                self.assertFalse(result.is_error)
                self.assertIn(
                    "wifi_wtp_profile_list",
                    {tool["name"] for tool in result.structured_content["result"]},
                )

                result = await client.call_tool(
                    "call_tool",
                    {"name": "wifi_wtp_profile_list", "arguments": {"vdom": "example"}},
                )
                self.assertFalse(result.is_error)
                cmdb_get.assert_any_await("wireless-controller/wtp-profile", vdom="example")

    async def test_write_tools_are_not_searchable_or_callable(self):
        env = {"FORTIOS_HOST": "https://fortios.invalid", "FORTIOS_API_TOKEN": "test"}
        with patch.dict(os.environ, env):
            async with Client(http_entrypoint.mcp) as client:
                for name in sorted(http_entrypoint.WRITE_TOOLS):
                    with self.subTest(name=name):
                        search = await client.call_tool("search_tools", {"query": name})
                        self.assertFalse(search.is_error)
                        found = {tool["name"] for tool in search.structured_content["result"]}
                        self.assertTrue(found.isdisjoint(http_entrypoint.WRITE_TOOLS))
                        for tool, arguments in (
                            (name, {}),
                            ("call_tool", {"name": name, "arguments": {}}),
                        ):
                            result = await client.call_tool(tool, arguments, raise_on_error=False)
                            self.assertTrue(result.is_error, (name, tool, result))
                            self.assertIn("unknown tool", str(result.content).lower())


if __name__ == "__main__":
    unittest.main()
