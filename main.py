"""
MCP Server Boilerplate
Model Context Protocol server implementation
"""

import asyncio
import json
from typing import Any, Sequence
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import (
    Tool,
    TextContent,
    ImageContent,
    EmbeddedResource,
    Prompt,
    PromptArgument,
    Resource,
)


# Initialize the MCP server
app = Server("charger-discovery-server")


@app.list_tools()
async def handle_list_tools() -> list[Tool]:
    """
    List available tools that the AI can use
    """
    return [
        Tool(
            name="get_charger_info",
            description="Get information about a charger by ID",
            inputSchema={
                "type": "object",
                "properties": {
                    "charger_id": {
                        "type": "string",
                        "description": "The unique identifier of the charger"
                    }
                },
                "required": ["charger_id"]
            }
        ),
        Tool(
            name="search_chargers",
            description="Search for chargers based on location or criteria",
            inputSchema={
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "Location to search for chargers"
                    },
                    "max_results": {
                        "type": "number",
                        "description": "Maximum number of results to return",
                        "default": 10
                    }
                },
                "required": ["location"]
            }
        ),
        Tool(
            name="calculate_charging_time",
            description="Calculate charging time based on battery capacity and charger power",
            inputSchema={
                "type": "object",
                "properties": {
                    "battery_capacity_kwh": {
                        "type": "number",
                        "description": "Battery capacity in kWh"
                    },
                    "charger_power_kw": {
                        "type": "number",
                        "description": "Charger power in kW"
                    },
                    "current_charge_percent": {
                        "type": "number",
                        "description": "Current battery charge percentage",
                        "default": 0
                    }
                },
                "required": ["battery_capacity_kwh", "charger_power_kw"]
            }
        )
    ]


@app.call_tool()
async def handle_call_tool(
    name: str, 
    arguments: dict[str, Any] | None
) -> Sequence[TextContent | ImageContent | EmbeddedResource]:
    """
    Handle tool calls from the AI
    """
    if arguments is None:
        arguments = {}
    
    if name == "get_charger_info":
        charger_id = arguments.get("charger_id")
        if not charger_id:
            raise ValueError("charger_id is required")
        
        # TODO: Implement actual charger lookup logic
        return [
            TextContent(
                type="text",
                text=f"Charger {charger_id} information:\n"
                     f"- Status: Available\n"
                     f"- Power: 50 kW\n"
                     f"- Connector Type: CCS\n"
                     f"- Location: Sample Location"
            )
        ]
    
    elif name == "search_chargers":
        location = arguments.get("location")
        if not location:
            raise ValueError("location is required")
        max_results = arguments.get("max_results", 10)
        
        # TODO: Implement actual search logic
        return [
            TextContent(
                type="text",
                text=f"Found {max_results} chargers near {location}:\n"
                     f"1. Charger A - 50 kW - 0.5 miles away\n"
                     f"2. Charger B - 150 kW - 1.2 miles away\n"
                     f"3. Charger C - 50 kW - 2.0 miles away"
            )
        ]
    
    elif name == "calculate_charging_time":
        battery_capacity = arguments.get("battery_capacity_kwh")
        charger_power = arguments.get("charger_power_kw")
        current_charge = arguments.get("current_charge_percent", 0)
        
        if battery_capacity is None or charger_power is None:
            raise ValueError("battery_capacity_kwh and charger_power_kw are required")
        
        # Calculate remaining capacity to charge
        remaining_capacity = battery_capacity * (1 - current_charge / 100)
        
        # Calculate time (assuming 80% efficiency for AC charging)
        charging_time_hours = remaining_capacity / (charger_power * 0.8)
        charging_time_minutes = charging_time_hours * 60
        
        return [
            TextContent(
                type="text",
                text=f"Charging Time Calculation:\n"
                     f"- Battery Capacity: {battery_capacity} kWh\n"
                     f"- Current Charge: {current_charge}%\n"
                     f"- Remaining Capacity: {remaining_capacity:.2f} kWh\n"
                     f"- Charger Power: {charger_power} kW\n"
                     f"- Estimated Time: {charging_time_hours:.2f} hours ({charging_time_minutes:.0f} minutes)"
            )
        ]
    
    else:
        raise ValueError(f"Unknown tool: {name}")


@app.list_resources()
async def handle_list_resources() -> list[Resource]:
    """
    List available resources (data sources)
    """
    return [
        Resource(
            uri="charger://locations",
            name="Charger Locations",
            description="List of all charger locations",
            mimeType="application/json"
        ),
        Resource(
            uri="charger://stats",
            name="Charger Statistics",
            description="Statistics about charger usage and availability",
            mimeType="application/json"
        )
    ]


@app.read_resource()
async def handle_read_resource(uri: str) -> str:
    """
    Read a resource by URI
    """
    if uri == "charger://locations":
        # TODO: Implement actual data retrieval
        data = {
            "locations": [
                {"id": "1", "name": "Downtown Station", "power": 50},
                {"id": "2", "name": "Highway Rest Stop", "power": 150},
                {"id": "3", "name": "Shopping Mall", "power": 50}
            ]
        }
        return json.dumps(data, indent=2)
    
    elif uri == "charger://stats":
        # TODO: Implement actual statistics retrieval
        data = {
            "total_chargers": 100,
            "available": 75,
            "in_use": 20,
            "maintenance": 5
        }
        return json.dumps(data, indent=2)
    
    else:
        raise ValueError(f"Unknown resource: {uri}")


@app.list_prompts()
async def handle_list_prompts() -> list[Prompt]:
    """
    List available prompt templates
    """
    return [
        Prompt(
            name="find_nearby_chargers",
            description="Prompt template for finding nearby chargers",
            arguments=[
                PromptArgument(
                    name="location",
                    description="The location to search for chargers",
                    required=True
                ),
                PromptArgument(
                    name="max_distance",
                    description="Maximum distance in miles",
                    required=False
                )
            ]
        ),
        Prompt(
            name="charging_plan",
            description="Create a charging plan for a trip",
            arguments=[
                PromptArgument(
                    name="start_location",
                    description="Starting location",
                    required=True
                ),
                PromptArgument(
                    name="end_location",
                    description="Destination location",
                    required=True
                ),
                PromptArgument(
                    name="battery_capacity",
                    description="Vehicle battery capacity in kWh",
                    required=True
                )
            ]
        )
    ]


@app.get_prompt()
async def handle_get_prompt(
    name: str, 
    arguments: dict[str, str] | None
) -> Prompt:
    """
    Get a prompt template with arguments filled in
    """
    if arguments is None:
        arguments = {}
    
    if name == "find_nearby_chargers":
        location = arguments.get("location", "unknown location")
        max_distance = arguments.get("max_distance", "10")
        
        return Prompt(
            name=name,
            arguments=[],
            messages=[
                {
                    "role": "user",
                    "content": {
                        "type": "text",
                        "text": f"Find all available chargers near {location} within {max_distance} miles. "
                               f"Show me their power ratings, connector types, and current availability status."
                    }
                }
            ]
        )
    
    elif name == "charging_plan":
        start = arguments.get("start_location", "unknown")
        end = arguments.get("end_location", "unknown")
        capacity = arguments.get("battery_capacity", "unknown")
        
        return Prompt(
            name=name,
            arguments=[],
            messages=[
                {
                    "role": "user",
                    "content": {
                        "type": "text",
                        "text": f"Create a charging plan for a trip from {start} to {end}. "
                               f"The vehicle has a {capacity} kWh battery. "
                               f"Find optimal charging stops along the route, considering charging speed, "
                               f"availability, and route efficiency."
                    }
                }
            ]
        )
    
    else:
        raise ValueError(f"Unknown prompt: {name}")


async def main():
    """
    Main entry point for the MCP server
    """
    # Run the server using stdio transport
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())
