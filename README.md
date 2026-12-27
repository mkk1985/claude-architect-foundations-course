# Claude Architecture Foundations — from zero to production-minded AI

An independent, hands-on learning course by **Kalyan Maruvada**. Designed for newcomers to Claude and experienced engineers pursuing Claude Certified Architect – Foundations (CCAR-F, often called CCAF).

> NOT an official Anthropic course, endorsement, exam dump, or guarantee of certification. All exercises and practice questions here are original. Claude and Anthropic are trademarks of their respective owners.

**License:** [Apache License 2.0](LICENSE) · [Notice](NOTICE)

## Start here

No AI subscription, API key or paid software is required for the offline core. You need Python 3.10+ and a terminal; Git is helpful. On macOS, use a recent Python installation and `python3`. On Windows, use `py -3` instead of `python3` if needed.

```bash
cd claude-architect-foundations-course
python3 -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\\Scripts\\Activate.ps1
python -m unittest discover -s tests -v
python -m examples.demo
```

The demo simulates model responses; it does not pretend to be a live Claude model. Optional integrations need credentials and the relevant packages. Read [setup](course/00-start-here.md) before enabling them.

## An eight-week route (about 65–85 focused hours)

| Week | Lesson | Practical outcome | Blueprint |
|---|---|---|---|
| 1 | [Getting started](course/00-start-here.md) | First model call, message anatomy, JSON and tests | Prerequisite |
| 2 | [Agent loops and orchestration](course/01-agent-architecture.md) | Safe service desk agent, delegation, state | D1 · 27% |
| 3 | [Tools and MCP](course/02-tools-mcp.md) | Typed tools, MCP resource and server | D2 · 18% |
| 4 | [Claude Code](course/03-claude-code.md) | Repository rules, skills, plans, review pipeline | D3 · 20% |
| 5 | [Prompting and extraction](course/04-prompting.md) | Validated schema, recovery, batch planning | D4 · 20% |
| 6 | [Context and reliability](course/05-reliability.md) | Evidence, review routing, degraded operation | D5 · 15% |
| 7 | [Six projects](projects/README.md) | Apply skills to unfamiliar business problems | All |
| 8 | [Knowledge checks](assessments/practice.md) and [readiness](course/06-readiness.md) | Assess weak points and explain trade-offs | All |

The curriculum is aligned to the public CCAR-F exam guide v1.1 (November 2026); consult the official guide for current requirements. The guide describes 60 questions in 120 minutes, a scaled passing score of 720/1000 (not necessarily 72% raw accuracy), a USD 125 fee, and 12-month credential validity. Pearson VUE lists eligibility through the Claude Partner Network; verify your access before booking. The course time is an estimate and not a substitute for real experience.

## Architecture you will learn

```mermaid
flowchart LR
    U[User] --> O[Coordinator / application]
    O --> M[Claude messages API or Agent SDK]
    M -->|Tool request| G[Policy gate]
    G -->|Authorized| T[Local tool or MCP server]
    G -->|Blocked| H[Human review queue]
    T -->|Typed result| O
    O -->|Scoped tasks| S[Specialist agents]
    S -->|Evidence + gaps| O
    O --> V[Schema / evidence validation]
    V --> R[Response and audit record]
```

## Repository guide

- `course/`: lessons, explanations, worked examples, exercises and solutions
- `src/`: standard-library learning implementations
- `examples/`: runnable offline demo and optional real integrations
- `tests/`: deterministic unit tests; no network, no secrets
- `fixtures/`: synthetic inputs
- `projects/`: six build briefs, acceptance criteria and reference paths
- `assessments/`: original scenario-based questions and rationales
- `.claude/`: example project instructions, scoped rules, read-only skill and agent
- `.github/workflows/`: offline verification when published to GitHub
- [Sources and version notes](SOURCES.md), [security](SECURITY.md), [contributing](CONTRIBUTING.md)

## Optional live learning

Use a separate virtual environment for optional packages (`pip install -r requirements-live.txt`). Select an active model ID from your Claude account and export `ANTHROPIC_MODEL` and `ANTHROPIC_API_KEY` in your shell. Do not paste the key into an issue, commit or screenshot. Live calls may incur charges. No live calls are performed automatically by the tests or CI.

See [publishing instructions](PUBLISHING.md) to create a standalone public course repo. Prefer completing projects as you read, rather than memorizing answers.

## Course evaluation

[Independent evaluation rubric](evaluation/README.md) maps the 30 public objectives to lessons and practical evidence. Run `python evaluation/evaluate_course.py` for weighted structural coverage, link integrity and offline test results. See [results](evaluation/results.json) for the build-time check; live integrations and independent learner review remain open.

### Release guardrails

Run `python evaluation/release_guardrails.py` before pushing. The gate scans text for common credential patterns, rejects local environment files and unsafe CI settings, and checks the SDK sample for permission bypass. It is a teaching safeguard, not a comprehensive secret scanner. Additional adversarial tests cover malformed tool calls, duplicate IDs, untrusted identity arguments, excessive iteration budgets, unsupported evidence and escalation. Live integrations remain opt-in.
