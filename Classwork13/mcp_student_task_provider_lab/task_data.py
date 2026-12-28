"""Assignment descriptions only. No task solutions are stored here."""

TASKS = {
    "T1": {
        "title": "Build a course search function",
        "objective": (
            "Implement a Python function that searches a supplied list of course "
            "records using a case-insensitive query."
        ),
        "requirements": [
            "Accept a search term and a list of course records.",
            "Search course code and course title.",
            "Perform case-insensitive matching.",
            "Return all matching records.",
            "Handle an empty search term clearly.",
        ],
        "deliverables": [
            "course_search.py",
            "At least four tests.",
            "A short explanation of the search logic.",
        ],
    },
    "T2": {
        "title": "Implement prerequisite validation",
        "objective": (
            "Determine whether all prerequisites for a target course appear in "
            "the student's completed-course list."
        ),
        "requirements": [
            "Accept a target course and its required prerequisite codes.",
            "Accept the student's completed course codes.",
            "Report eligibility and identify missing prerequisites.",
            "Handle unknown or incomplete input explicitly.",
            "Do not infer eligibility when required information is missing.",
        ],
        "deliverables": [
            "prerequisite_checker.py",
            "Tests for satisfied, missing, and unknown prerequisites.",
            "A short explanation of the validation rules.",
        ],
    },
    "T3": {
        "title": "Calculate credit hours with validation",
        "objective": (
            "Implement a credit-hour calculator that validates each input "
            "before calculating a total."
        ),
        "requirements": [
            "Accept a collection of course credit-hour values.",
            "Reject negative values.",
            "Reject non-numeric values.",
            "Handle missing values.",
            "Return a clear error for invalid input.",
        ],
        "deliverables": [
            "credit_calculator.py",
            "Unit tests for valid and invalid cases.",
            "A short explanation of validation decisions.",
        ],
    },
    "T4": {
        "title": "Write a pytest test suite",
        "objective": (
            "Create a test suite for one of the functions implemented in T1, "
            "T2, or T3."
        ),
        "requirements": [
            "Include a normal input case.",
            "Include an empty input case.",
            "Include an invalid input case.",
            "Include a boundary case.",
            "Include an expected error case.",
        ],
        "deliverables": [
            "A pytest test file.",
            "Test execution output.",
            "A short explanation of test coverage.",
        ],
    },
    "T5": {
        "title": "Design a task dependency DAG",
        "objective": (
            "Represent an academic registration workflow as a directed acyclic "
            "graph and determine a valid execution order."
        ),
        "requirements": [
            "Include course-detail retrieval.",
            "Include prerequisite-requirement retrieval.",
            "Include completed-course retrieval.",
            "Include prerequisite validation.",
            "Include eligibility-report preparation.",
            "Identify independent and dependent tasks.",
            "Provide a valid and an invalid topological order.",
        ],
        "deliverables": [
            "A DAG diagram.",
            "A valid task ordering.",
            "An explanation of the dependencies.",
        ],
    },
}

PROJECT_BRIEF = """
Project 1: MCP Student Task Provider

The MCP server distributes programming assignments to students. It exposes task
titles, task descriptions, requirements, deliverables, and project rules.
Students must implement the tasks themselves in a separate Python project.
The server does not solve tasks, execute student code, or grade submissions.
"""

PROJECT_RULES = """
1. The MCP server is a task-distribution service only.
2. Do not add solution code or answer-generation tools to this server.
3. Do not execute student code on the server.
4. Students implement and test their work locally.
5. Use fictional sample data only.
6. Students must explain and demonstrate their own implementation.
"""
