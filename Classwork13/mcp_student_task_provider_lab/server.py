"""MCP server that distributes task instructions and nothing more."""

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

from task_data import TASKS, PROJECT_BRIEF, PROJECT_RULES

mcp = MCPServer(
    "Student Task Provider",
    instructions=(
        "You are an MCP assignment-distribution server. "
        "Your role is only to provide project and task instructions. "
        "Do not solve tasks, generate code, execute submissions, or grade students."
    ),
)


@mcp.tool()
def list_tasks() -> list[dict]:
    """List available student task IDs and titles without providing solutions."""
    return [
        {"task_id": task_id, "title": task["title"]}
        for task_id, task in TASKS.items()
    ]


@mcp.tool()
def get_task(task_id: str) -> dict:
    """Retrieve the instructions, requirements, and deliverables for one task."""
    normalized_id = task_id.strip().upper()
    if normalized_id not in TASKS:
        valid_ids = ", ".join(TASKS)
        raise ToolError(
            f"Unknown task ID '{normalized_id}'. Available task IDs: {valid_ids}"
        )
    return {"task_id": normalized_id, **TASKS[normalized_id]}


@mcp.resource("project://brief")
def project_brief() -> str:
    """Read the overall project brief and purpose."""
    return PROJECT_BRIEF


@mcp.resource("project://rules")
def project_rules() -> str:
    """Read the project boundaries and student responsibilities."""
    return PROJECT_RULES


@mcp.prompt()
def implementation_task(task_id: str) -> str:
    """Create a reusable instruction that tells a student to implement a task independently."""
    normalized_id = task_id.strip().upper()
    if normalized_id not in TASKS:
        raise ValueError(f"Unknown task ID: {normalized_id}")

    task = TASKS[normalized_id]
    requirements = "\n".join(f"- {item}" for item in task["requirements"])
    deliverables = "\n".join(f"- {item}" for item in task["deliverables"])

    return (
        "You are a lab instructor presenting an assignment. Do not provide a solution.\n"
        f"Task: {task['title']}\n"
        f"Objective: {task['objective']}\n"
        f"Requirements:\n{requirements}\n"
        f"Deliverables:\n{deliverables}\n"
        "The student must implement, test, and explain the work independently."
    )


if __name__ == "__main__":
    print("Run with: mcp run server.py --transport streamable-http")
