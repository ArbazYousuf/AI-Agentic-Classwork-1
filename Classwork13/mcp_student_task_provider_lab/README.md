# Project 1 — MCP Student Task Provider

## Project purpose

In this first project, the MCP server acts only as a **task provider**. It gives students the practical tasks they must complete. It does not solve the tasks, execute student work, provide completed code, or return model-generated answers.

Students use an MCP client to discover and retrieve the task instructions. They then perform the programming work themselves in their own project.

This is an introductory MCP exercise. **Do not integrate Ollama or an LLM in Project 1.** Ollama tool-calling can be introduced as a later project after students understand MCP discovery and task retrieval.

## Learning outcomes

Students will:
1. Explain the MCP client-server architecture.
2. Connect a Python MCP client to a server.
3. Discover MCP tools.
4. Request the project task list.
5. Retrieve an individual task.
6. Read a task brief as an MCP resource.
7. Complete the assigned programming work independently.
8. Explain the difference between retrieving a task and executing that task.

## What the MCP server provides

| MCP capability | Purpose |
|---|---|
| `list_tasks` tool | Lists task IDs and titles only |
| `get_task` tool | Returns the instructions for one task |
| `project://brief` resource | Describes the project and submission requirements |
| `project://rules` resource | Provides constraints and academic integrity rules |
| `implementation_task` prompt | Provides a reusable instruction for displaying a selected task |

The server contains task descriptions, not solutions.

## 3-hour schedule

| Time | Activity | Duration |
|---|---|---:|
| 00:00–00:15 | Explain MCP and the project objective | 15 min |
| 00:15–00:35 | Install dependencies and inspect files | 20 min |
| 00:35–01:00 | Start server; discover tools and resources | 25 min |
| 01:00–01:10 | Break | 10 min |
| 01:10–01:25 | Retrieve and understand assigned tasks | 15 min |
| 01:25–02:35 | Students implement their assigned work | 70 min |
| 02:35–02:50 | Run tests and demonstrate implementation | 15 min |
| 02:50–03:00 | Reflection and submission check | 10 min |
| **Total** | | **180 min** |

## Requirements

- Python 3.11+
- Terminal / PowerShell
- VS Code or another Python IDE
- Internet access for initial package installation
- No Ollama, API key, or LLM is required

## Installation

Create a virtual environment.

### Windows PowerShell

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Linux Mint / Ubuntu / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Start the MCP server

Terminal 1:

```bash
mcp run server.py --transport streamable-http
```

The local endpoint is:

```text
http://127.0.0.1:8000/mcp
```

Leave this terminal running.

## Start the student client

Terminal 2:

```bash
python student_client.py
```

The client should show:
- server connection information;
- the available task-provider tools;
- the task list;
- the project brief and rules.

To retrieve a particular task:

```bash
python student_client.py --task T1
```

Other task IDs are `T2`, `T3`, `T4`, and `T5`.

## Expected client output

The exact SDK formatting may vary, but the output should resemble:

```text
Connected to MCP task provider.

Available tools:
- list_tasks
- get_task

PROJECT TASKS
T1 - Build a course search function
T2 - Implement prerequisite validation
T3 - Calculate credit hours with validation
T4 - Write unit tests
T5 - Design a task dependency DAG

TASK T1
Objective:
Implement a Python function that searches a supplied list of course records.

Requirements:
1. Accept a search term.
2. Search course code and title without case sensitivity.
3. Return matching course records.
4. Handle an empty search term.
5. Write tests for matching and non-matching terms.

Deliverables:
- Python source file
- Unit tests
- Short explanation
```

The task provider returns the assignment instructions only. It does not return a solution.

## Student tasks

### T1 — Build a course search function

Create a Python function that searches a list of course dictionaries.

Requirements:
1. Accept a search term.
2. Search course code and course title.
3. Search must be case-insensitive.
4. Return all matching records.
5. Handle an empty query clearly.

Deliver:
- `course_search.py`
- at least four tests
- a short explanation of the search logic

### T2 — Implement prerequisite validation

Create a function that receives:
- a target course;
- a list of required prerequisite course codes;
- a list of completed course codes.

Return whether all prerequisites have been completed and identify missing prerequisites.

Do not assume a student is eligible if required information is missing.

Deliver:
- `prerequisite_checker.py`
- tests for satisfied, missing, and unknown prerequisites

### T3 — Calculate credit hours with validation

Create a function that calculates the total credit hours for a list of courses.

Requirements:
- reject negative credit hours;
- reject non-numeric values;
- reject missing values;
- return a clear error message;
- test normal and invalid cases.

Deliver:
- `credit_calculator.py`
- unit tests

### T4 — Write unit tests

Select one of your functions from T1–T3 and create a pytest test suite.

Include:
- normal input;
- empty input;
- invalid input;
- boundary case;
- expected error case.

Deliver:
- test file;
- test execution output;
- short explanation of test coverage.

### T5 — Design a task dependency DAG

Draw a directed acyclic graph for a small academic registration workflow.

Tasks:
- retrieve course details;
- retrieve prerequisite requirements;
- retrieve completed courses;
- validate prerequisites;
- prepare an eligibility report.

Identify:
- independent tasks;
- dependent tasks;
- one valid topological order;
- one example of an invalid order.

Deliver:
- DAG diagram;
- task ordering;
- explanation of dependencies.

## Suggested group allocation

The instructor may assign one task to each group or let every student complete T1–T4 and assign T5 as a group discussion.

## Testing and demonstration

Students must demonstrate:
1. MCP server running.
2. Client discovering the tools.
3. Client retrieving a task by ID.
4. Their own implementation running separately from the MCP server.
5. Unit tests passing.

The MCP server is not responsible for running student code.

## Submission

Submit:
- source code;
- test files;
- terminal output or screenshots;
- task explanation;
- a short reflection describing how MCP delivered the task and how the student implemented it.

## Marking rubric (100 marks)

| Criterion | Marks |
|---|---:|
| MCP server connection and tool discovery | 15 |
| Correct task retrieval | 10 |
| Implementation correctness | 30 |
| Input validation and error handling | 15 |
| Unit tests | 15 |
| Explanation and demonstration | 10 |
| Code organization | 5 |
| **Total** | **100** |

## Important project boundary

The MCP server is an assignment-distribution interface only.

It must not:
- solve the programming tasks;
- generate completed student submissions;
- execute student code;
- modify student files;
- connect to real university records;
- grade or approve student work.

Students are responsible for implementation, testing, and explanation.
