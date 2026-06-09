from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent
import asyncio

app = Server("mon-serveur-mcp")

@app.list_tools()
async def list_tools() -> list[Tool]:
    return [
        Tool(
            name="get_system_info",
            description="Retourne les infos système : OS, CPU, RAM.",
            inputSchema={"type": "object", "properties": {}},
        ),
        Tool(
            name="get_disk_usage",
            description="Calcule la taille d'un dossier en Mo.",
            inputSchema={
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "Chemin du dossier"}
                },
                "required": ["path"],
            },
        ),
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    from tools import get_system_info, get_disk_usage
    if name == "get_system_info":
        result = get_system_info()
    elif name == "get_disk_usage":
        result = get_disk_usage(arguments["path"])
    else:
        result = f"Outil inconnu : {name}"
    return [TextContent(type="text", text=result)]

async def main():
    async with stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream, app.create_initialization_options())

if __name__ == "__main__":
    asyncio.run(main())
