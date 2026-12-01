"""Expose common FortiOS reads and a searchable catalog of other reads."""

import os

from fastmcp.server import create_proxy
from fastmcp.server.transforms.search import BM25SearchTransform
from fastmcp.server.transforms.visibility import Visibility
from server import mcp as upstream

# Upstream tools that call a POST, PUT, or DELETE, plus the generic
# ``service_call`` and ``monitor_action`` tools that can do the same.
# ``monitor_network_ping`` is POST but only probes, so it stays visible.
WRITE_TOOLS = frozenset(
    {
        "antivirus_profile_create",
        "cmdb_create",
        "cmdb_delete",
        "cmdb_update",
        "firewall_address_create",
        "firewall_address_delete",
        "firewall_address_update",
        "firewall_addrgrp_create",
        "firewall_addrgrp_delete",
        "firewall_ippool_create",
        "firewall_policy_create",
        "firewall_policy_delete",
        "firewall_policy_move",
        "firewall_policy_update",
        "firewall_service_create",
        "firewall_vip_create",
        "firewall_vip_delete",
        "ips_sensor_create",
        "ips_sensor_delete",
        "log_fortianalyzer_setting_update",
        "monitor_action",
        "monitor_firewall_session_close",
        "monitor_user_disconnect",
        "monitor_vpn_ipsec_tunnel_down",
        "monitor_vpn_ipsec_tunnel_up",
        "monitor_vpn_ssl_delete_user",
        "router_bgp_update",
        "router_static_create",
        "router_static_delete",
        "router_static_update",
        "service_call",
        "system_admin_create",
        "system_admin_delete",
        "system_dhcp_server_create",
        "system_dns_update",
        "system_global_update",
        "system_interface_create",
        "system_interface_delete",
        "system_interface_update",
        "system_ntp_update",
        "user_group_create",
        "user_group_delete",
        "user_ldap_create",
        "user_local_create",
        "user_local_delete",
        "user_local_update",
        "user_radius_create",
        "vpn_ipsec_phase1_create",
        "vpn_ipsec_phase1_delete",
        "vpn_ipsec_phase1_update",
        "vpn_ipsec_phase2_create",
        "vpn_ipsec_phase2_delete",
        "vpn_ssl_portal_create",
        "vpn_ssl_portal_delete",
        "vpn_ssl_settings_update",
        "wifi_vap_create",
        "wifi_vap_delete",
        "wifi_wtp_deauthorize",
    }
)

DIRECT_TOOLS = (
    "cmdb_list",
    "cmdb_get",
    "monitor_get",
    "log_get",
    "firewall_policy_list",
    "firewall_policy_get",
    "firewall_policy6_list",
    "firewall_address_list",
    "firewall_address_get",
    "firewall_addrgrp_list",
    "firewall_addrgrp_get",
    "firewall_service_list",
    "firewall_service_grp_list",
    "firewall_vip_list",
    "firewall_vip_get",
    "firewall_ippool_list",
    "monitor_firewall_session_list",
    "monitor_firewall_address_dynamic",
    "system_status",
    "system_resource_usage",
    "system_ha_status",
    "system_interface_list",
    "system_interface_get",
    "system_vdom_list",
    "system_global_get",
    "system_dhcp_server_list",
    "monitor_interface_stats",
    "router_static_list",
    "router_static_get",
    "router_static6_list",
    "router_bgp_get",
    "router_sdwan_get",
    "monitor_router_ipv4",
    "monitor_router_ipv6",
    "monitor_router_lookup",
    "monitor_sdwan_health_check",
    "vpn_ipsec_phase1_list",
    "vpn_ipsec_phase1_get",
    "vpn_ipsec_phase2_list",
    "vpn_ipsec_phase2_get",
    "vpn_ssl_settings_get",
    "monitor_vpn_ipsec",
    "monitor_vpn_ssl_list",
    "user_local_list",
    "user_group_list",
    "user_radius_list",
    "user_ldap_list",
    "monitor_user_firewall",
    "ips_sensor_list",
    "antivirus_profile_list",
    "webfilter_profile_list",
    "dnsfilter_profile_list",
    "application_list_profiles",
    "log_traffic_forward",
    "log_traffic_local",
    "log_event_system",
    "log_event_vpn",
    "log_event_user",
    "monitor_network_arp_list",
    "monitor_network_lldp_neighbors",
    "monitor_router_lookup6",
    "monitor_sdwan_members",
    "monitor_network_ping",
    "system_dhcp_server_get",
    "firewall_service_get",
    "firewall_vipgrp_list",
    "firewall_central_snat_list",
    "monitor_vpn_certificate_valid",
    "monitor_interface_dhcp_status",
    "monitor_router_statistics",
)

mcp = create_proxy(
    upstream,
    name="FortiOS MCP Server",
    instructions=(
        "Use direct FortiOS retrieval tools or search for another read "
        "operation and call it by name. Ping performs a network probe."
    ),
)
mcp.add_transform(Visibility(False, names=set(WRITE_TOOLS)))
mcp.add_transform(BM25SearchTransform(always_visible=list(DIRECT_TOOLS)))


def main() -> None:
    if os.environ.get("MCP_TRANSPORT", "stdio") == "streamable-http":
        mcp.run(
            transport="http",
            host=os.environ.get("MCP_HOST", "0.0.0.0"),
            port=int(os.environ.get("MCP_PORT", "8000")),
        )
    else:
        mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
