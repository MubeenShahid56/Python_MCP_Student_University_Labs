# T5 — Academic registration dependency DAG

```mermaid
graph TD
  A[Retrieve course details] --> D[Validate prerequisites]
  B[Retrieve prerequisite requirements] --> D
  C[Retrieve completed courses] --> D
  D --> E[Prepare eligibility report]
```

- **Independent tasks:** A, B, and C can run in parallel because none depends on another.
- **Dependent task:** D waits for all three retrieval tasks. E waits for D.
- **Valid topological order:** A, B, C, D, E (B, C, A, D, E is also valid).
- **Invalid order:** D, A, B, C, E, because D appears before its inputs.
- This is a DAG: edges point from prerequisite tasks to tasks that need their results; there is no cycle.
