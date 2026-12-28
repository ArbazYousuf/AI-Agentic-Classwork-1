"""MCP server exposing a fictional university academic assistant."""

import json

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

from academic_data import (
    REGISTRATION_POLICY,
    calculate_credit_hours as calculate_hours,
    check_prerequisite as check_prerequisite_logic,
    get_course,
    get_course_capacity,
    search_courses as search_courses_logic,
)

mcp = MCPServer(
    "University Academic Assistant",
    instructions=(
        "You provide access to a fictional teaching catalogue. "
        "Use the exposed tools and resources for sample academic information. "
        "Never present sample data as an official university record."
    ),
)


@mcp.tool()
def search_courses(query: str) -> list[dict]:
    """Search the sample university course catalogue by code, title, or department."""
    try:
        return search_courses_logic(query)
    except ValueError as exc:
        raise ToolError(str(exc)) from exc


@mcp.tool()
def check_prerequisite(course_code: str, completed_courses: list[str]) -> dict:
    """Check whether a student has completed all sample prerequisites for a course."""
    try:
        return check_prerequisite_logic(course_code, completed_courses)
    except ValueError as exc:
        raise ToolError(str(exc)) from exc


@mcp.tool()
def calculate_credit_hours(first_course_hours: int, second_course_hours: int) -> dict:
    """Add two course credit-hour values after validating that they are non-negative integers."""
    try:
        return calculate_hours(first_course_hours, second_course_hours)
    except ValueError as exc:
        raise ToolError(str(exc)) from exc


@mcp.tool()
def get_course_capacity_tool(course_code: str) -> dict:
    """Get fictional course capacity and remaining seats from the sample catalogue."""
    try:
        return get_course_capacity(course_code)
    except ValueError as exc:
        raise ToolError(str(exc)) from exc


@mcp.resource("university://policies/registration")
def registration_policy() -> str:
    """Read the fictional sample registration policy."""
    return REGISTRATION_POLICY


@mcp.resource("university://courses/{course_code}")
def course_record(course_code: str) -> dict:
    """Read a course record from the fictional sample catalogue."""
    try:
        return json.dumps(get_course(course_code), indent=2)
    except ValueError as exc:
        raise ToolError(str(exc)) from exc


@mcp.prompt()
def academic_guidance(student_question: str, course_code: str) -> str:
    """Create a reusable instruction for explaining an academic prerequisite question."""
    return (
        "You are assisting with a fictional academic catalogue. "
        "Answer the student's question using only the supplied course record "
        "and registration policy. Do not invent rules, course availability, or student "
        "history. If information is missing, state what must be checked. "
        f"Student question: {student_question}\n"
        f"Course code: {course_code}\n"
        "Explain the prerequisite evidence and distinguish sample data from official records."
    )


if __name__ == "__main__":
    # The SDK CLI runs this server for the selected transport.
    # This block is useful only for direct execution diagnostics.
    print("Use: mcp run server.py --transport streamable-http")
