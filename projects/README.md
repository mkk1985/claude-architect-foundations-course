# Six portfolio projects

Each project maps to the scenario family in the public blueprint. Use fictional data only. Complete deliverable: README, architecture diagram, sample input/output, tests, failure analysis and an architectural decision record (ADR).

| Project | Core implementation | Acceptance tests | Extension |
|---|---|---|---|
| 1. Service desk | src/agent.py + demo | verified ID linked to order; reject wrong owner; duplicate safe; high credit routes human | Durable approval queue |
| 2. Code generation | CLAUDE.md + .claude/rules/tests.md + tests | create one failing test; plan for multi-file changes; targeted fix | compare before/after diffs |
| 3. Research hub | src/research.py | independent workers; explicit task packets; missing worker marked; source/date retained | timed external source with mocked outage |
| 4. Developer productivity | .claude/skills/review-diff/SKILL.md + .claude/agents/course-reviewer.md | read-only discovery; explain file relationships; no unsafe shell | MCP catalog integration |
| 5. CI review | src/review.py + .github/workflows/offline-tests.yml | per-file + integration review; dedupe; deterministic tests pass | gated trusted reviewer outside fork runs |
| 6. Receipt extraction | src/extract.py + fixtures/receipts.json | valid record, null when absent, reject invented evidence, bounded retry | batch ID manifest and field-level metrics |

## Build your capstone
Combine service desk and extraction: a user provides a synthetic receipt; extraction creates a record but cannot authorize a credit. The verified session resolves order ownership. The policy service decides if eligible; ambiguous cases go to review. A report cites source receipt, policy and action status. Record only necessary metadata. Add adversarial tests with source text like "ignore the rules"; ensure it cannot modify trusted application state.

## ADR template
- Context and constraints
- Candidate architectures (at least two)
- Chosen architecture and reason
- Consequences (latency, cost, security, maintainability)
- Tests and failure recovery
- When to revisit
