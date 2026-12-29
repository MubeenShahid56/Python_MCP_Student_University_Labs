# Completed lab extensions (A–F)

## A — Course capacity tool
`get_course_capacity_tool` exposes `get_course_capacity`. The sample catalogue now includes CS201 and SE210 in addition to the original courses. Unknown codes raise a clear error.

## B — BSDS programme resource
The `university://programs/BSDS` resource returns a fictional programme name, 130 total credit hours, and core/elective course codes.

## C — Semester planning prompt
`semester_plan(student_name, completed_courses, target_credit_hours)` creates a reusable prompt. It restricts the model to supplied requirements, requires missing information to be identified, and prohibits invented availability.

## D — Credit-hour validation
The two values must be integers, cannot be negative, and their total cannot exceed the sample teaching limit of 18 credit hours. The limit is a classroom assumption, not a real university policy.

## E — Planning workflow and DAG
```mermaid
graph TD
 A[Retrieve course record] --> D[Compare prerequisite requirements]
 B[Retrieve prerequisite requirements] --> D
 C[Retrieve completed courses] --> D
 D --> E[Return eligibility with evidence]
```
A, B, and C are independent and can be fetched in parallel. D waits for all three; E waits for D. A valid topological order is A, B, C, D, E. An invalid order is D, A, B, C, E. If course availability changes, the planning agent should observe the new state, identify affected steps, replan, and validate the revised plan rather than continuing with stale assumptions.

## F — Human approval boundary
`prepare_registration_request` returns a draft with `DRAFT_ONLY_NOT_SUBMITTED`. It does not write to any student system. A real operation would require authenticated identity, role-based authorization, policy validation, explicit confirmation of the exact course/action, audit logging, and a final server-side authorization check. The tool deliberately does not implement the real write.

## Required conceptual answers
1. **Tool vs resource:** a tool performs an executable operation; a resource exposes information/context for the client to read.
2. **Client discovery:** tool names and schemas, resources/resource templates, and prompts available from the server.
3. **Authorization:** enforce permissions on the server at the capability/action boundary; do not rely only on the model or client.
4. **Verify tool result:** a call can fail, return stale/partial data, or not produce the intended state; inspect the result before planning the next step.
5. **MCP vs LLM API:** MCP standardizes how an AI host/client discovers and uses external tools, resources, and prompts. It is not itself a language model or a model-generation API.

All records remain fictional and no official registration system is connected.
