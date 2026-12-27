# 01 · Agentic architecture and orchestration (27%)

**Estimated time:** 12–15 hours. **Objectives:** D1.1–D1.7. A workflow runs predefined steps; an agent chooses some steps dynamically. Choose the simplest arrangement that meets the business problem.

## D1.1 — Understand the agent loop
Think of a helpful librarian. Asked for a book, she may check the catalog, then stock, then respond. Claude emits a tool request, not the actual operation. Your app validates and runs it, then returns its result. The model sees the result and can choose another tool or finish.
```mermaid
sequenceDiagram
    participant U as User
    participant A as App
    participant C as Claude
    participant T as Tool
    U->>A: Check my training order
    A->>C: Messages + tool definitions
    C-->>A: tool_use id=t1
    A->>T: Validate then execute
    T-->>A: Typed outcome
    A->>C: Previous assistant blocks + tool_result t1
    C-->>A: end_turn + text
    A-->>U: Result
```
In [agent.py](../src/agent.py), observe `agent_loop` and `ScriptedModel`. The model response's `tool_use` stop reason means continue; `end_turn` means the turn completed. A text block can occur alongside a tool request. Never search for the word "done" or assume text is final. If max_tokens or another stop reason interrupts, preserve state and report incomplete. Some server tools may return pause_turn; follow the API's continuation contract for those tools. Circuit breakers cap runtime/cost; exhausting them is not success.

```python
from src.agent import Session, execute
session = Session("C-1")  # derived from trusted authentication
print(execute(session, "lookup_order", {"order_id":"O-100"}))
print(execute(session, "verify_session", {}))
print(execute(session, "lookup_order", {"order_id":"O-100"}))
```
Expected: permission error, verified, then amount 35. When multiple tool requests arrive, correlate every result with its tool-use ID in the next user message. Run independent reads concurrently when safe; do not parallelize dependent or conflicting writes.

## D1.2 — Coordinator and specialists
A coordinator assigns work, controls dependencies and assembles results. Specialists receive scoped tasks and return structured evidence. For independent tasks, parallel execution reduces elapsed time; if task B needs task A's findings, sequence them. Do not assume child agents know parent dialogue. Avoid narrow task decomposition that answers only a subset of a broad research question. Validate coverage before publishing a report.

Example: an enterprise software selection needs performance, data governance and deployment evidence. The coordinator sends each specialist an explicit topic, desired output, sources and constraints. Findings are returned with citations; gaps become follow-up tasks or visible caveats.

[research.py](../src/research.py) uses ThreadPoolExecutor to illustrate orchestration. Unlike a real Agent SDK agent, workers are plain functions; this allows reproducible tests. Run the demo and intentionally replace a worker with one throwing TimeoutError. The remaining evidence survives. In production handle timeout/cancellation using bounded network calls; the example does not enforce a wall-clock worker timeout.

## D1.3 — Define agents, delegate, pass state explicitly
In the optional [SDK example](../examples/live_sdk.py), the coordinator has Agent delegation, the specialist is scoped and receives an explicit source in its prompt. The blueprint historically names this tool Task; modern documentation names it Agent. Availability and auto-approval are distinct: tools determines what exists; allowed_tools determines what can be automatically approved. Neither substitutes for backend permissions.

Example task packet:
```json
{"task_id":"r17","question":"Evaluate rollout risk","source_ids":["R-18"],"constraints":["No unsupported claims"],"deliverable":"claims with evidence, date and gaps"}
```
Have the coordinator check every returned claim and whether all task IDs are accounted for. Store a checkpoint manifest outside the context window where agents can resume. Never put access tokens into handoffs.

## D1.4 — Deterministic prerequisites and handoffs
An instruction such as "always confirm identity" is guidance, not a reliable guarantee. Business-critical actions need an application gate: known authenticated identity, ownership, verified state, allowed transition, amount limits, and approval status. Our mock credit operation uses a $50 threshold and returns a business error for bigger transactions. The threshold is fictional. Repeated requests return the same simulated outcome through a session-scoped idempotency key; real systems require durable atomic writes.

```python
from src.agent import Session, execute
s = Session("C-1")
execute(s,"verify_session",{})
print(execute(s,"request_credit",{"order_id":"O-300"}))
```
Expected: business error, human approval required. A human handoff must carry reason, task ID, evidence and attempted steps; never imply success.

## D1.5 — Hooks and policy
PreToolUse intercepts a proposed action before execution, e.g. deny file edits in a read-only audit. PostToolUse observes the result; it can record or normalize permitted metadata, but cannot undo a write. Hooks are programmatic interventions, useful for deterministic enforcement. The backend still applies authorization.
```python
from claude_agent_sdk import HookMatcher
from examples.sdk_hook import block_unsafe_tools
hooks = {"PreToolUse": [HookMatcher(matcher="Bash|Write|Edit", hooks=[block_unsafe_tools])]}
# pass hooks=hooks to ClaudeAgentOptions
```
See the SDK version's hook docs for exact supported result-update fields. Don't blindly rewrite source evidence. In a normalization step retain original IDs, units and error status; pass a concise safe representation to the model.

## D1.6 — Decompose tasks
Use a fixed pipeline for known stages: extract → validate → route. Use dynamic investigation when new findings determine the next question. For a wide code review, analyze each file independently, then perform a cross-file integration review (see D4.6). A single huge request tends to dilute attention and creates inconsistent findings. Avoid overcomplicated multi-agent systems for a single predictable API call.

## D1.7 — Sessions, resume, fork
A session is conversational state; a persistent manifest is application state. Resume when previous facts remain valid; if tools or files changed, notify the agent and refresh relevant evidence. For substantially stale context, start a new session with a verified summary. Fork a session to investigate two alternatives without contaminating either. The SDK exposes resume and fork_session (see version reference). Claude Code can name a session via `claude --name audit-lab` and resume via `claude --resume audit-lab`. Keep snapshots free of credentials.
```python
from src.research import save_manifest
save_manifest(".state/run.json", {"pending":["review"],"complete":["extract"],"source_version":"v2"})
```
A manifest is not a substitute for transactional guarantees. Revalidate state after restart and avoid repeating an already completed mutation.

## Lab
Run `python -m examples.demo` and open tests/test_course.py. Add tests for: (1) wrong owner, (2) duplicate action, (3) max_tokens, (4) missing tool call, (5) a specialist failure. Then design a human-review interface that returns explicit status. **Reference solution:** Agent and reliability test classes already implement the first three and partial failure; missing calls should return incomplete/missing_tool_calls. A review record must include actual status, reason, evidence and correlating ID.

## Decision checklist
- Is control flow based on structured stop reasons, not natural language?
- Are sensitive operations enforced outside the model?
- Do subagents receive exact context and least-privilege tools?
- Are failure, partial completion, budget cutoff and recovery distinct?
