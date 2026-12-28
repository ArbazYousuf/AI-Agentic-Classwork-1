"""Student client: discovers and retrieves assignment instructions."""

import argparse
import anyio
from mcp import Client
from mcp.types import TextContent, TextResourceContents

MCP_URL = "http://127.0.0.1:8000/mcp"


def print_result(result) -> None:
    if result.is_error:
        print("Server returned an error.")
    if result.structured_content is not None:
        print(result.structured_content)
        return
    for block in result.content:
        if isinstance(block, TextContent):
            print(block.text)


async def main(task_id: str | None) -> None:
    async with Client(MCP_URL) as client:
        print("Connected to MCP task provider.\n")

        tools = await client.list_tools()
        print("Available tools:")
        for tool in tools.tools:
            print(f"- {tool.name}")

        print("\nPROJECT TASKS")
        tasks_result = await client.call_tool("list_tasks", {})
        print_result(tasks_result)

        print("\nPROJECT BRIEF")
        brief = await client.read_resource("project://brief")
        for item in brief.contents:
            if isinstance(item, TextResourceContents):
                print(item.text)

        print("\nPROJECT RULES")
        rules = await client.read_resource("project://rules")
        for item in rules.contents:
            if isinstance(item, TextResourceContents):
                print(item.text)

        if task_id:
            print(f"\nTASK {task_id.upper()}")
            task_result = await client.call_tool(
                "get_task", {"task_id": task_id}
            )
            print_result(task_result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Retrieve assignment instructions from the MCP task provider."
    )
    parser.add_argument(
        "--task",
        help="Optional task ID, for example T1, T2, T3, T4, or T5.",
    )
    args = parser.parse_args()
    anyio.run(main, args.task)
