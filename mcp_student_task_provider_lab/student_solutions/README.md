# Project 1 — Completed student task solutions

The original MCP task-provider server remains unchanged and still only distributes assignments, as required by its project boundary. The implementations below live separately in `student_solutions/`; the server does not execute or return them.

## Tasks completed
- T1: case-insensitive search by course code or title.
- T2: prerequisite checking; missing source information returns `unknown`, never an assumed approval.
- T3: validated credit-hour sum with clear errors for empty, missing, non-numeric, and negative values.
- T4: pytest coverage of normal, empty, invalid, boundary, and expected-error cases.
- T5: DAG, parallel tasks, valid/invalid topological orders in `DAG_solution.md`.

## Run tests
From this directory (the folder containing `student_solutions`):
```bash
python -m pip install pytest
python -m pytest student_solutions -v
```

## Architecture connection to the lecture
The MCP server is a task-provider environment. The client discovers tools and reads resources; it does not itself perform the student's task. T5 applies goal decomposition and dependency planning: three retrieval subtasks can run in parallel, then validation, then report preparation.
