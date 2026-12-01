# FortiOS MCP

Runs the FortiOS MCP server in a container for the cluster. The source is not stored in this repo. The Dockerfile clones the upstream project [paoloamato2/fortinet-mcp-server](https://github.com/paoloamato2/fortinet-mcp-server) at a pinned commit and installs its locked dependencies with `uv`. The [OpenSearch MCP](../opensearch/README.md) build pins its package version.

The server listens at `http://fortios-mcp:8000/mcp` on `fortios-net`, shared with LibreChat; its port is not published to the host.

## Setup

Run these commands from the project root.

1. If the root `.env` does not already exist, copy the template:

   ```bash
   cp .env.example .env
   ```

   Set `FORTIOS_HOST`, `FORTIOS_API_TOKEN` (create it under System > Administrators > REST API Admin), and `FORTIOS_VERIFY_SSL`. A read-only API profile is a good choice while testing.

2. Start it through the root compose file, which builds the image:

   ```bash
   podman compose -f compose.yaml -f compose.podman.yaml up -d --build fortios-mcp
   ```

   If the container keeps the old image, use `podman compose -f compose.yaml -f compose.podman.yaml up -d --force-recreate fortios-mcp`.

## Updating the upstream version

The pinned commit is the `UPSTREAM_REF` build argument in [Dockerfile](./Dockerfile). To move to a newer commit, review the upstream tools and update the write blocklist and direct-tool selection in [http_entrypoint.py](./http_entrypoint.py), then rebuild and run the catalog tests.

## Notes

- Known write tools are blocked, but the blocklist is tied to the pinned upstream version. Use a read-only API profile and restrict who can use the connection. The direct `monitor_network_ping` tool sends a network probe.
- The root `.env` holds the API token and is excluded by the root `.gitignore`.
- LibreChat connects to this server using [librechat.yaml](../../librechat/librechat.yaml).
