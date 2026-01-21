# MCP Server - Charger Discovery Module

A Model Context Protocol (MCP) server implementation for charger discovery and management.

## Features

- **Tools**: Three example tools for charger operations
  - `get_charger_info`: Get information about a specific charger
  - `search_chargers`: Search for chargers by location
  - `calculate_charging_time`: Calculate charging time based on battery and charger specs

- **Resources**: Data sources accessible by the AI
  - Charger locations
  - Charger statistics

- **Prompts**: Predefined prompt templates
  - Find nearby chargers
  - Create charging plans for trips

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the MCP server:
```bash
python main.py
```

The server communicates via stdio (standard input/output), which is the standard way MCP servers interact with clients.

## Configuration

To use this server with an MCP client (like Claude Desktop), add it to your MCP configuration:

```json
{
  "mcpServers": {
    "charger-discovery": {
      "command": "python",
      "args": ["/path/to/main.py"]
    }
  }
}
```

## Development

- Modify the `call_tool()` function to implement your actual charger lookup logic
- Update `read_resource()` to connect to your data sources
- Customize prompts in `get_prompt()` for your use case

## License

MIT

