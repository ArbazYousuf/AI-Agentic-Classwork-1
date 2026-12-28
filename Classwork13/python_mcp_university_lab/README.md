# Hands-on Python MCP Lab: University Academic Assistant

**Duration:** 3 hours  
**Level:** Undergraduate / Graduate  
**Python:** 3.11+  
**SDK:** Official Model Context Protocol Python SDK v2 (`mcp[cli]`)  
**Transport:** Streamable HTTP  
**Network:** Internet is required only to install Python packages. The demo application itself uses local sample data.

## Learning outcomes

By the end of the lab, students will be able to:

1. Explain the MCP host-client-server architecture.
2. Build an MCP server with tools, resources, and prompts.
3. Connect a separate Python client to the server.
4. Discover tools, call tools, read resources, and render prompts.
5. validate inputs and handle tool errors.
6. Test business logic and perform an end-to-end smoke test.
7. Explain why MCP is an interface protocol, not an LLM or database.

## What students will build

A local University Academic Assistant MCP server exposing:

| Capability | MCP primitive | Example |
|---|---|---|
| Search the sample course catalogue | Tool | `search_courses` |
| Check a prerequisite | Tool | `check_prerequisite` |
| Calculate credit hours | Tool | `calculate_credit_hours` |
| Read registration policy | Resource | `university://policies/registration` |
| Read a course record | Resource template | `university://courses/CS301` |
| Prepare an academic guidance instruction | Prompt | `academic_guidance` |

All data is fictional teaching data. It is not connected to a real university database and must not be used for real student decisions.

---

## 3-hour teaching plan

| Time | Activity | Duration |
|---|---|---:|
| 00:00–00:15 | MCP architecture, host/client/server, protocol concepts | 15 min |
| 00:15–00:35 | Environment setup and project inspection | 20 min |
| 00:35–01:10 | Build and explain the MCP server | 35 min |
| 01:10–01:20 | Break | 10 min |
| 01:20–01:50 | Run server and build the MCP client | 30 min |
| 01:50–02:15 | Test tools, resources, prompts, and error cases | 25 min |
| 02:15–02:40 | Student extension exercises | 25 min |
| 02:40–03:00 | Assessment, debugging, and submission | 20 min |
| **Total** | | **180 min** |

## 1. Requirements

- Python 3.11 or later
- Terminal / PowerShell
- VS Code or another Python editor
- Internet access for initial package installation
- No API key and no paid LLM account are required

Check Python:

```bash
python --version
```

On some Linux systems, use:

```bash
python3 --version
```

## 2. Create and activate a virtual environment

Open a terminal in this project directory.

### Windows PowerShell

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

If PowerShell blocks activation, use Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

The requirements file installs the official MCP Python SDK with its CLI extras. The SDK's current v2 API uses `MCPServer` and `Client`; this lab intentionally follows that API rather than older v1 tutorials that import `FastMCP` from `mcp.server.fastmcp`.

Verify:

```bash
python -c "import mcp; print('MCP SDK import successful')"
mcp --help
```

## 4. Inspect the project

```text
python_mcp_university_lab/
├── README.md
├── requirements.txt
├── server.py
├── client.py
├── academic_data.py
├── test_logic.py
└── tests/
    └── test_academic_data.py
```

Responsibilities:

- `academic_data.py`: fictional data and business logic, independent of MCP.
- `server.py`: exposes business logic as MCP tools, resources, and prompts.
- `client.py`: connects to the running server and exercises the protocol.
- `test_logic.py`: simple executable tests without a test framework.
- `tests/test_academic_data.py`: pytest unit tests.

## 5. Start the MCP server

Open **Terminal 1** and run:

```bash
mcp run server.py --transport streamable-http
```

Expected startup behaviour: the server starts locally and listens at:

```text
http://127.0.0.1:8000/mcp
```

Keep this terminal running. Do not type client commands into the server terminal.

If the `mcp` command is not found, confirm the virtual environment is active and run:

```bash
python -m pip install -r requirements.txt
```

If port 8000 is already in use, stop the other process or consult the current SDK CLI help for the installed version's transport/host/port options.

## 6. Run the MCP client

Open **Terminal 2**, activate the same virtual environment, and run:

```bash
python client.py
```

The client will:
1. connect to the MCP endpoint;
2. list tools;
3. call `search_courses`;
4. call `check_prerequisite`;
5. call `calculate_credit_hours`;
6. read the registration policy resource;
7. read a course resource template;
8. list and render the academic guidance prompt;
9. demonstrate a controlled tool error.

Expected output (minor formatting differences may occur by SDK version):

```text
Connected to: University Academic Assistant
Protocol version: 2026-07-28

TOOLS
- search_courses
- check_prerequisite
- calculate_credit_hours
- get_course_capacity_tool

SEARCH COURSES: data
[{'code': 'DS201', 'title': 'Introduction to Data Science', 'credit_hours': 3, ...}]

CHECK PREREQUISITE: CS301 for CS401
{'eligible': True, 'message': 'Prerequisite satisfied: CS301 is completed.'}

CALCULATE CREDIT HOURS: 4 + 3
{'total_credit_hours': 7}

REGISTRATION POLICY RESOURCE
Registration teaching policy: students must satisfy prerequisites and programme rules...

COURSE RESOURCE: CS301
{'code': 'CS301', 'title': 'Data Structures', ...}

PROMPTS
- academic_guidance

RENDERED PROMPT
Use the supplied academic records and official policy context...
```

The exact display of structured content depends on the SDK result type. The sample client prints structured output when available and text content as a fallback.

## 7. Test the business logic

With the virtual environment active:

```bash
python test_logic.py
```

Expected:

```text
PASS: course search
PASS: prerequisite satisfied
PASS: prerequisite not satisfied
PASS: credit-hour calculation
All logic tests passed.
```

Run pytest if installed through the development requirements:

```bash
pytest -q
```

Expected:

```text
4 passed
```

## 8. Explore the MCP server with MCP Inspector (optional)

The SDK CLI includes a development command:

```bash
mcp dev server.py
```

This command uses the MCP Inspector and may require Node.js / `npx` on the system. Use the URL printed by the command. In the Inspector:

1. Open **Tools** and inspect the available tool schemas.
2. Call `search_courses` with `query="data"`.
3. Call `check_prerequisite` with `course_code="CS401"` and `completed_courses=["CS301"]`.
4. Open **Resources** and read `university://policies/registration`.
5. Open the course resource template and read `university://courses/CS301`.
6. Open **Prompts** and render `academic_guidance`.

Do not run `mcp dev` and the HTTP server on the same port simultaneously unless you configure separate ports.

## 9. Understand the code

### Server

`MCPServer("University Academic Assistant", instructions=...)` creates the server.

- `@mcp.tool()` registers an executable capability.
- `@mcp.resource("URI")` exposes a fixed resource.
- `@mcp.resource("URI/{variable}")` exposes a resource template.
- `@mcp.prompt()` registers a reusable prompt template.

The SDK derives input schemas from Python type hints and docstrings. The server does not expose every function in the project automatically; only decorated capabilities are exposed.

### Client

`Client("http://127.0.0.1:8000/mcp")` connects over Streamable HTTP.

- `list_tools()` discovers tools.
- `call_tool(name, arguments)` invokes a tool.
- `read_resource(uri)` reads a resource.
- `list_prompts()` discovers prompts.
- `get_prompt(name, arguments)` renders a prompt.

MCP is not the LLM. This lab's client calls tools directly. A model-enabled host could decide which discovered tool to call based on a user's request.

## 10. Student exercises

### Exercise A — Add a new tool (5 marks)

Create `get_course_capacity(course_code: str)`.

It should return:
- course code;
- maximum seats;
- enrolled students;
- remaining seats.

Add at least two course records to the sample data. Validate unknown course codes and test both valid and invalid inputs.

### Exercise B — Add a resource (5 marks)

Create a resource:

```text
university://programs/BSDS
```

Return a fictional programme outline containing:
- programme name;
- total credit hours;
- core course codes;
- elective course codes.

Read it from the client.

### Exercise C — Add a prompt (5 marks)

Create a prompt called `semester_plan` with arguments:
- `student_name`;
- `completed_courses`;
- `target_credit_hours`.

The rendered prompt must instruct an AI host to use only supplied programme requirements, identify missing information, and avoid inventing course availability.

### Exercise D — Add validation and error handling (5 marks)

Improve `calculate_credit_hours` so it rejects:
- negative values;
- non-integer values;
- a total greater than a defined teaching limit.

Return a clear, actionable error. Test every condition.

### Exercise E — Planning extension (5 marks)

Design a workflow that determines whether a student can register for a target course:
1. retrieve the course record;
2. retrieve prerequisite requirements;
3. compare requirements with completed courses;
4. return eligibility and explain the evidence.

Draw a DAG for the workflow and identify which retrieval tasks can run in parallel.

### Exercise F — Human approval boundary (5 marks)

Design (do not connect to a real student system) a `prepare_registration_request` tool that only prepares a draft. It must not submit or modify an official registration record. Explain what additional authorization and confirmation would be required before a real write operation.

## 11. Submission requirements

Submit a ZIP containing:

- completed source code;
- updated tests;
- a screenshot or copied terminal output showing the server running;
- a screenshot or copied client output;
- answers to the following questions:
  1. What is the difference between an MCP tool and a resource?
  2. What does the MCP client discover from the server?
  3. Where should authorization be enforced?
  4. Why should a tool result be verified?
  5. How does MCP differ from an LLM API?

## 12. Marking rubric

| Component | Marks |
|---|---:|
| Environment setup and successful server startup | 10 |
| Three working MCP tools | 20 |
| Resource and resource-template implementation | 15 |
| Prompt implementation | 10 |
| Client discovery and calls | 15 |
| Tests and error handling | 10 |
| Student extensions and explanation | 15 |
| Code quality and submission evidence | 5 |
| **Total** | **100** |

## 13. Troubleshooting

### `ModuleNotFoundError: No module named 'mcp'`

Activate the virtual environment and reinstall:

```bash
python -m pip install -r requirements.txt
```

### `mcp: command not found`

The CLI extra may not be installed, or the virtual environment may not be active:

```bash
python -m pip install "mcp[cli]"
```

### Connection refused

- Confirm Terminal 1 is still running.
- Confirm the endpoint is `http://127.0.0.1:8000/mcp`.
- Check whether port 8000 is occupied.
- Ensure client and server use the same environment only if they need the same package installation; they must target the same endpoint.

### Tool returns an error

Inspect:
- exact tool name;
- argument names and types;
- required fields;
- server terminal output;
- `result.is_error` in the client.

### Old tutorials do not work

This lab targets the official SDK v2 API. Older v1 examples commonly use:

```python
from mcp.server.fastmcp import FastMCP
```

The v2 API uses:

```python
from mcp.server import MCPServer
```

Do not mix v1 and v2 imports or client patterns in one project.

## References

- Official MCP Python SDK documentation: https://py.sdk.modelcontextprotocol.io/
- Official SDK repository: https://github.com/modelcontextprotocol/python-sdk
- MCP specification and concepts: https://modelcontextprotocol.io/

**Instructor note:** SDK APIs and protocol versions evolve. This lab follows the official Python SDK v2 documentation available when it was prepared. If the SDK changes, consult the current official documentation before changing the imports or client lifecycle.
