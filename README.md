# CARLA
**Cognitive Analytic Retrieval & Logic Architecture**

Modular platform for unstructured data intelligence using the Model Context Protocol (MCP).

## Overview
CARLA is a system designed to ingest, process, and query unstructured data through interoperable MCP servers. It provides AI agents with standardized access to private knowledge bases.

## Project Structure
- **`mcp-config-manager/`**: MCP server for managing configuration and server registrations.
- **`DESIGN.txt`**: Technical blueprint for project modularity and scaling.

## Architecture
This project uses a modular "sidecar" pattern:
- **Isolation**: Every module resides in its own folder with its own virtual environment.
- **Execution**: Modules are triggered via standardized `run.ps1` scripts.
- **MCP Integration**: Tools are exposed as MCP servers for seamless integration with LLM agents.

## Getting Started
To add a new server/tool to the platform:
1. Create a new subdirectory for the module.
2. Initialize a dedicated virtual environment.
3. Implement the `run.ps1` entry point.
4. Register the new server via the `mcp-config-manager`.
