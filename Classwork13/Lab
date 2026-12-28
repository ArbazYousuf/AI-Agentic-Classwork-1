student_facilitation_agent/
│
├── main.py
├── environment.py
├── planner.py
├── dependency_graph.py
├── replanner.py
│
├── mcp_server.py
├── mcp_client.py
│
├── data/
│   ├── students.json
│   ├── courses.json
│   └── policies.json
│
└── requirements.txt

python -m venv venv

venv\Scripts\activate

pip install mcp networkx

data/students.json
{
  "S101": {
    "name": "Ali",
    "completed_courses": ["CS101", "CS201", "CS301"],
    "failed_courses": [],
    "cgpa": 3.1,
    "registration_hold": false
  },
  "S102": {
    "name": "Ahmed",
    "completed_courses": ["CS101", "CS201"],
    "failed_courses": ["CS301"],
    "cgpa": 2.4,
    "registration_hold": false
  },
  "S103": {
    "name": "Sara",
    "completed_courses": ["CS101", "CS201", "CS301"],
    "failed_courses": [],
    "cgpa": 3.5,
    "registration_hold": true
  }
}

data/courses.json
{
  "CS301": {
    "name": "Data Structures",
    "available": true,
    "prerequisites": ["CS201"]
  },
  "CS401": {
    "name": "Advanced Algorithms",
    "available": true,
    "prerequisites": ["CS301"]
  },
  "CS402": {
    "name": "Artificial Intelligence",
    "available": false,
    "prerequisites": ["CS301"]
  }
}

data/policies.json
{
  "registration_rules": [
    "All prerequisites must be passed.",
    "Students with registration holds cannot register.",
    "Courses must be available in the current semester."
  ]
}

Task: Implement environment.py to load these JSON files and provide functions to retrieve student records, course information and registration policies.

Implement a planning system in planner.py.

Problem: Resolve the registration problem for student S101 who wants CS401.

The agent must decompose the goal into subtasks.
Goal: Resolve CS401 registration problem
1. Identify student
2. Retrieve academic record
3. Retrieve course information
4. Retrieve registration policy
5. Check prerequisites
6. Check registration restrictions
7. Check course availability
8. Determine eligibility
9. Generate recommendation

planner.py
def create_plan():

    tasks = [
        "identify_student",
        "retrieve_transcript",
        "retrieve_course",
        "retrieve_policy",
        "check_prerequisites",
        "check_restrictions",
        "check_availability",
        "determine_eligibility",
        "generate_response"
    ]

    return tasks

dependency_graph.py
import networkx as nx

G = nx.DiGraph()

G.add_edges_from([
    ("identify_student", "retrieve_transcript"),
])

if nx.is_directed_acyclic_graph(G):
    print("Valid DAG")
    print("Execution order:", list(nx.topological_sort(G)))
else:
    print("Invalid dependency graph: cycle detected")

1. Print the DAG execution order.
2. Identify which tasks can execute independently.
3. Add an incorrect dependency that creates a cycle.
4. Detect the cycle.
5. Remove the incorrect dependency and generate a valid execution order.

def forward_planning(student, course):

    print("Current state:", student)

    print("Step 1: Retrieve transcript")

    print("Step 2: Retrieve course prerequisites")

    print("Step 3: Check prerequisite completion")

    print("Step 4: Check registration restrictions")

    print("Step 5: Determine eligibility")

def backward_planning(student, course):

    required_conditions = [
        "prerequisites_completed",
        "no_registration_hold",
        "course_available"
    ]

    return required_conditions

replanner.py
def replan(student, course):

    if not course["available"]:

        print("Original plan is invalid.")

        print("Replanning...")

        alternatives = ["CS402"]

        print("Alternative courses:", alternatives)

        return alternatives

    return [course]

mcp_server.py
import json
from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("UniversityServices")

BASE = Path(__file__).parent / "data"

def load_data(filename):
    with open(BASE / filename, encoding="utf-8") as f:
        return json.load(f)

@mcp.tool()
def get_student(student_id: str) -> str:
    """Retrieve a student academic record."""
    students = load_data("students.json")

    return json.dumps(
        students.get(student_id, {"error": "Student not found"})
    )

@mcp.tool()
def get_course(course_id: str) -> str:
    """Retrieve course information."""
    courses = load_data("courses.json")

    return json.dumps(
        courses.get(course_id, {"error": "Course not found"})
    )

@mcp.tool()
def check_prerequisites(student_id: str, course_id: str) -> str:
    """Check whether a student completed course prerequisites."""

    students = load_data("students.json")
    courses = load_data("courses.json")

    student = students.get(student_id)
    course = courses.get(course_id)

    if not student or not course:
        return json.dumps({"error": "Student or course not found"})

    completed = student["completed_courses"]
    required = course["prerequisites"]

    missing = [c for c in required if c not in completed]

    return json.dumps({
        "passed": len(missing) == 0,
        "missing_courses": missing
    })

@mcp.resource("university://policies/registration")
def registration_policy() -> str:
    """Registration policy information."""
    return json.dumps(load_data("policies.json"))

@mcp.prompt()
def analyze_registration(student_id: str, course_id: str) -> str:
    """Reusable template for analyzing registration eligibility."""
    return (
        f"Analyze registration eligibility for student {student_id} "
        f"and course {course_id}. Check prerequisites, restrictions, "
        "course availability, and applicable registration policy. "
        "Explain the evidence and identify any unresolved checks."
    )

if __name__ == "__main__":
    mcp.run(transport="stdio")

mcp_client.py
import asyncio
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():

    server_path = Path(__file__).parent / "mcp_server.py"

    server_params = StdioServerParameters(
        command="python",
        args=[str(server_path)]
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            tools = await session.list_tools()

            print("Available MCP tools:")

            for tool in tools.tools:
                print(tool.name, tool.description)

            result = await session.call_tool(
                "check_prerequisites",
                {
                    "student_id": "S101",
                    "course_id": "CS401"
                }
            )

            print("Tool result:")
            print(result.content)

asyncio.run(main())

python mcp_client.py

Connect their planner, environment and MCP services.

main.py
from environment import *
from planner import create_plan

def registration_agent(student_id, course_id):

    student = get_student_record(student_id)
    course = get_course_record(course_id)

    if not student:
        return "Student record not found."

    if not course:
        return "Course not found."

    print("\nPLANNING WORKFLOW")

    for task in create_plan():
        print("Executing:", task)

    missing = [
        c for c in course["prerequisites"]
        if c not in student["completed_courses"]
    ]

    if missing:
        return f"Not eligible. Missing prerequisites: {missing}"

    if student["registration_hold"]:
        return "Registration blocked due to an administrative hold."

    if not course["available"]:
        return "Course unavailable. Replanning required."

    return "Student is eligible for registration."

if __name__ == "__main__":

    result = registration_agent("S101", "CS401")

    print("\nFINAL RESULT:")
    print(result)

Test:
Student	Course	Expected outcome
S101	CS401	Eligible
S102	CS401	Missing prerequisite
S103	CS401	Registration hold
S101	CS402	Course unavailable

