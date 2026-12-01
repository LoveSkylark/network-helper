---
name: fortios
description: Use when auditing FortiGate firewall policies, VDOMs, addresses, routes, sessions, or traffic logs for a customer, including finding unused firewall policies.
compatibility: Requires the fortios MCP server (http://fortios-mcp:8000/mcp). Use with the network-core skill.
---

# FortiGate

Read-only use of the FortiGate MCP. FortiGates are `dc1-fw-fgt01` and `dc2-fw-fgt01`. Follow the customer scoping rules in `network-core`, and never switch VDOM without asking first.

## Tools

The server exposes 70 direct operations plus `search_tools` and `call_tool`. Use direct tools for common operations:

- `firewall_policy_list`, `firewall_address_list`, `firewall_addrgrp_list`, `firewall_vip_list`: firewall objects.
- `cmdb_list` and `cmdb_get`: any other configuration object.
- `monitor_get` and the `monitor_*` tools: live status and counters, such as policy hit counts and sessions.
- `log_get` and the `log_*` tools: traffic and event logs.

For other read operations, call `search_tools` and then `call_tool` with the returned name and arguments. Use `count`, `start`, and `format_fields` with `cmdb_list` to reduce response size.

Known write operations (including generic `service_call` and `monitor_action`) are blocked from search and calls. `monitor_network_ping` is available and performs a network probe. Use a read-only FortiGate API profile as well.

## Workflow: find unused firewall policies

1. Confirm the customer, FortiGate, and VDOM. Ask if unclear.
2. Use `cmdb_list` to list the policies in that VDOM.
3. Search for `monitor_firewall_policy_stats` and call it for hit counts or last-used data, or try `monitor_get` as a fallback.
4. List policies with zero hits over the period. Check `log_get` for recent traffic if the counters are unreliable.
5. Report the policy IDs, names, and the period checked. Do not recommend removing a policy without confirming it with the operator.

## Open items

- `monitor_firewall_policy_stats` returns HTTP 424 `policy-lookup` on FortiOS v7.4.13, while the upstream server targets 7.6.6. Confirm a working hit-count operation on the live server.
