"""Standalone MCP client for the University Academic Assistant."""

import anyio
from mcp import Client
from mcp.types import TextContent, TextResourceContents


MCP_URL = "http://127.0.0.1:8000/mcp"


def print_tool_result(result) -> None:
    """Print structured tool output where available, otherwise text content."""
    if result.is_error:
        print("TOOL ERROR:")
    if result.structured_content is not None:
        print(result.structured_content)
        return

    for block in result.content:
        if isinstance(block, TextContent):
            print(block.text)


async def main() -> None:
    async with Client(MCP_URL) as client:
        server_name = (
            client.server_info.name
            if client.server_info is not None
            else "Unknown MCP server"
        )
        print(f"Connected to: {server_name}")
        print(f"Protocol version: {client.protocol_version}")

        print("\nTOOLS")
        tools = await client.list_tools()
        for tool in tools.tools:
            print(f"- {tool.name}")

        print("\nSEARCH COURSES: data")
        search_result = await client.call_tool(
            "search_courses", {"query": "data"}
        )
        print_tool_result(search_result)

        print("\nCHECK PREREQUISITE: CS301 for CS401")
        prerequisite_result = await client.call_tool(
            "check_prerequisite",
            {"course_code": "CS401", "completed_courses": ["CS301"]},
        )
        print_tool_result(prerequisite_result)

        print("\nCALCULATE CREDIT HOURS: 4 + 3")
        hours_result = await client.call_tool(
            "calculate_credit_hours",
            {"first_course_hours": 4, "second_course_hours": 3},
        )
        print_tool_result(hours_result)

        print("\nCOURSE CAPACITY: CS301")
        capacity_result = await client.call_tool(
            "get_course_capacity_tool", {"course_code": "CS301"}
        )
        print_tool_result(capacity_result)

        print("\nREGISTRATION POLICY RESOURCE")
        policy = await client.read_resource(
            "university://policies/registration"
        )
        for item in policy.contents:
            if isinstance(item, TextResourceContents):
                print(item.text)

        print("\nCOURSE RESOURCE: CS301")
        course = await client.read_resource("university://courses/CS301")
        for item in course.contents:
            if isinstance(item, TextResourceContents):
                print(item.text)

        print("\nPROMPTS")
        prompts = await client.list_prompts()
        for prompt in prompts.prompts:
            print(f"- {prompt.name}")

        print("\nRENDERED PROMPT")
        prompt_result = await client.get_prompt(
            "academic_guidance",
            {
                "student_question": "Can I register for CS401?",
                "course_code": "CS401",
            },
        )
        for message in prompt_result.messages:
            content = message.content
            if isinstance(content, TextContent):
                print(content.text)

        print("\nCONTROLLED ERROR: unknown course")
        error_result = await client.call_tool(
            "check_prerequisite",
            {"course_code": "CS999", "completed_courses": []},
        )
        print_tool_result(error_result)
        print(f"is_error = {error_result.is_error}")


if __name__ == "__main__":
    anyio.run(main)
