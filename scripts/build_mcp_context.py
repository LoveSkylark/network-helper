import argparse
from pathlib import Path
import re

import yaml


SERVER_NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MAX_CONTEXT_BYTES = 65536


def read_context(context_path):
    context_bytes = context_path.read_bytes()
    if not context_bytes or len(context_bytes) > MAX_CONTEXT_BYTES:
        raise ValueError(f"Invalid context size: {context_path}")
    context = context_bytes.decode("utf-8")
    if not context.strip():
        raise ValueError(f"Empty context: {context_path}")
    return context


def build_config(config_path, context_dir, shared_context_path):
    with config_path.open(encoding="utf-8") as source:
        config = yaml.safe_load(source)

    shared_context = read_context(shared_context_path)
    for server_name in config["mcpServers"]:
        if not SERVER_NAME.fullmatch(server_name):
            raise ValueError(f"Invalid MCP server name: {server_name}")
        context_path = context_dir / f"{server_name}.md"
        context = read_context(context_path)
        config["mcpServers"][server_name]["serverInstructions"] = shared_context + "\n\n" + context

    return config


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--context-dir", required=True, type=Path)
    parser.add_argument("--shared-context", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    config = build_config(args.config, args.context_dir, args.shared_context)
    with args.output.open("w", encoding="utf-8") as output:
        yaml.safe_dump(config, output, sort_keys=False, allow_unicode=True)


if __name__ == "__main__":
    main()