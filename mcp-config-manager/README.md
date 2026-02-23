# Antigravity MCP Config Manager

Manage Antigravity MCP server configurations through a standardized interface.

## Features
- **Read Config**: View current `mcp_config.json`.
- **List Servers**: Overview of all registered servers.
- **Manage Servers**: Add, update, or remove configurations.

## Setup
The server runs in a dedicated virtual environment (Python 3.12).

```powershell
# Run manually
.\venv\Scripts\python.exe config_manager.py
```

## Adding to Antigravity
Register this server by adding it to your `mcp_config.json`:

```json
{
  "mcpServers": {
    "config-manager": {
      "command": "python",
      "args": []
    }
  }
}
```
*(Note: Use the absolute path to your venv's python executable if `python` is not in your path.)*