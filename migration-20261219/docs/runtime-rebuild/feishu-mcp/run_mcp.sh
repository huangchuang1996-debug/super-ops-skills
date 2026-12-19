#!/bin/sh
# Run the official Feishu/Lark MCP server on this cloud VM.
# Credentials are NOT stored here. They come from the runtime environment
# (injected, never typed on a command line):
#   ./run_mcp.sh
# The script never prints them.
set -eu
: "${FEISHU_APP_ID:?FEISHU_APP_ID is required}"
: "${FEISHU_APP_SECRET:?FEISHU_APP_SECRET is required}"
# Pass the secret via the process environment (APP_ID/APP_SECRET), never as a
# command-line argument: -a/-s would expose it in ps output.
exec env APP_ID="$FEISHU_APP_ID" APP_SECRET="$FEISHU_APP_SECRET" node "$HOME/workspace/feishu-mcp/node_modules/@larksuiteoapi/lark-mcp/dist/cli.js" mcp -t preset.default
