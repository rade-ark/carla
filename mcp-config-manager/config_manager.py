import json
import os
from pathlib import Path
from typing import Any, Dict, Optional
from mcp.server.fastmcp import FastMCP

# Path to Antigravity MCP config
# Defaulting to the verified path for this user
CONFIG_PATH = Path(os.path.expanduser("~")) / ".gemini" / "antigravity" / "mcp_config.json"

# Initialize FastMCP server
mcp = FastMCP("Antigravity Config Manager")

def load_config() -> Dict[str, Any]:
    """Load the MCP configuration from disk."""
    if not CONFIG_PATH.exists():
        return {"mcpServers": {}}
    
    # Check if file is empty
    if CONFIG_PATH.stat().st_size == 0:
        return {"mcpServers": {}}
        
    try:
        with open(CONFIG_PATH, 'r', encoding='utf-8-sig') as f:
            content = f.read().strip()
            if not content:
                return {"mcpServers": {}}
            return json.loads(content)
    except (json.JSONDecodeError, IOError) as e:
        # If it's a decode error, the file might be corrupted
        print(f"Error loading config: {e}")
        return {"mcpServers": {}}

def save_config(config: Dict[str, Any]) -> Optional[str]:
    """Save the MCP configuration to disk."""
    try:
        CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
        with open(CONFIG_PATH, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=4)
        return None
    except IOError as e:
        return f"Failed to save config: {str(e)}"

@mcp.tool()
def read_mcp_config() -> Dict[str, Any]:
    """Read the current Antigravity MCP configuration."""
    return load_config()

@mcp.tool()
def add_or_update_server(
    name: str, 
    command: str, 
    args: Optional[list[str]] = None, 
    env: Optional[Dict[str, str]] = None
) -> str:
    """
    Add or update an MCP server configuration.
    
    Args:
        name: Unique name for the MCP server.
        command: The command to run (e.g., 'python', 'node', or absolute path).
        args: List of arguments for the command.
        env: Dictionary of environment variables for the server.
    """
    full_config = load_config()
        
    if "mcpServers" not in full_config:
        full_config["mcpServers"] = {}
    
    server_entry: Dict[str, Any] = {"command": command}
    if args is not None:
        server_entry["args"] = args
    if env is not None:
        server_entry["env"] = env
        
    full_config["mcpServers"][name] = server_entry
    
    error = save_config(full_config)
    if error:
        return error
        
    return f"Server '{name}' has been successfully added/updated."

@mcp.tool()
def remove_server(name: str) -> str:
    """
    Remove an MCP server from the configuration.
    
    Args:
        name: The name of the server to remove.
    """
    full_config = load_config()
    if "error" in full_config:
        return full_config["error"]

    if "mcpServers" in full_config and name in full_config["mcpServers"]:
        del full_config["mcpServers"][name]
        error = save_config(full_config)
        if error:
            return error
        return f"Server '{name}' removed successfully."
    
    return f"Server '{name}' not found in configuration."

@mcp.tool()
def list_servers() -> str:
    """List all configured MCP servers with brief details."""
    config = load_config()
    if "error" in config:
        return config["error"]
        
    servers = config.get("mcpServers", {})
    if not servers:
        return "No MCP servers are currently configured."
    
    output = ["Current MCP Servers:"]
    for name, details in servers.items():
        cmd = details.get("command", "unknown")
        output.append(f"- {name} (Command: {cmd})")
    
    return "\n".join(output)

@mcp.tool()
def get_config_path() -> str:
    """Get the full path to the configuration file being managed."""
    return str(CONFIG_PATH)

if __name__ == "__main__":
    mcp.run()
