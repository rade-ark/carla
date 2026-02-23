# Antigravity MCP Config Manager

This is an MCP (Model Context Protocol) server designed to manage the configuration of your Antigravity MCP servers.

## Features

- **Read Config**: View the entire `mcp_config.json`.
- **List Servers**: See all configured servers at a glance.
- **Add/Update Server**: Easily add new MCP servers or modify existing ones.
- **Remove Server**: Delete servers from the configuration.

## Installation

1. Ensure you have Python 3.12 (or 3.11+) installed.
2. The project is set up in its own virtual environment.

```bash
# To run the server manually:
.\venv\Scripts\python.exe config_manager.py
```

## Config Location

The server manages the config file at:
`C:\Users\atrim\.gemini\antigravity\mcp_config.json`

## Adding to Antigravity

To register this server itself in Antigravity, add the following to your `mcp_config.json`:

```json
{
  "mcpServers": {
    "config-manager": {
      "command": "python",
      "args": [
        "c:/Users/atrim/OneDrive/Desktop/projects/ojass/mcp-config-manager/config_manager.py"
      ]
    }
  }
}
```
*(Note: Replace `python` with the path to your venv python if needed)*
