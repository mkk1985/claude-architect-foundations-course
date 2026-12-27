# 03 · Claude Code configuration and workflows (20%)

**Estimated time:** 10–12 hours. **Objectives:** D3.1–D3.6. Claude Code is a developer-facing agent capable of exploring and editing repositories and using tools. It is not simply autocomplete. First work in a disposable repo or feature branch.

## D3.1 — Instructions, hierarchy, imports
Use project CLAUDE.md for shared conventions, user-level ~/.claude/CLAUDE.md for personal preferences, and local/project-scoped files for non-shared instructions. Directory-specific instructions can become relevant as an agent explores files. Managed and security policies can take precedence; repository instructions aren't permission grants. Use @path imports to split long guidance, verify what is actually loaded and avoid duplicating or conflicting directives.
Open [CLAUDE.md](../CLAUDE.md). It specifies unit tests, synthetic fixtures and small diffs. A rule like "run unit tests" needs a concrete command; a rule that says "be secure" alone is too vague.

## D3.2 — Commands and skills
Reusable skills live in a directory containing SKILL.md. Project skills in .claude/skills/ are versionable; personal skills belong under ~/.claude/skills/. Older custom commands in .claude/commands/ are supported, with skills the more flexible approach. The skill frontmatter describes purpose, tool restrictions and arguments. With context: fork, it runs in a separate subagent context; include a concrete task and explicit input. It does not necessarily receive all surrounding dialogue. Open [review-diff skill](../.claude/skills/review-diff/SKILL.md). The allowed-tools list pre-approves those tools during skill use; it isn't an entire security boundary. The Explore agent is read-oriented.
Run interactive Claude Code in this course and invoke `/review-diff src/agent.py`. Verify that it cites actual lines, does not modify files, and distinguishes suggestions from evidence.

## D3.3 — Conditional rules
Open [tests rule](../.claude/rules/tests.md). Path-scoped glob patterns activate conventions for matched files, even when split across different directories. A glob is a pattern, not a regex. Avoid globally loading Terraform conventions for a Python change. Keep instructions concise and test interactions with real path patterns. Example:
```yaml
---
paths:
  - "infra/**/*.tf"
---
Use explicit resource names and review the plan before applying.
```

## D3.4 — Plan versus execution
Plan mode fits complex migrations, ambiguous requirements and architecture changes. It encourages read-only investigation and agreement on a plan before edits. Direct execution is appropriate for a clear, localized change with known tests. Exploration can be delegated to a read-only subagent with summarized evidence.
| Request | Best approach | Why |
|---|---|---|
| Fix a typo in a validation message | Direct | Low complexity and scope |
| Replace an authentication subsystem | Plan | Multiple interfaces, security implications |
| Understand legacy billing flow | Explore then plan | Avoid excessive context and premature edits |
Before executing a plan, specify affected files, acceptance tests, rollback, risk and assumptions. Review proposed commands individually.

## D3.5 — Iterative refinement
Start from an observable failure, reproduce it, add a failing test, make the minimum fix, run the test and regressions. For ambiguous features, use the interview pattern: ask targeted questions before implementation. Give input/output examples. For dependencies, resolve sequentially; parallelize independent investigations then integrate. Keep context fresh when restarting or revising.
Practice prompt: "Reading existing code first, propose a test for a missing receipt currency. Explain expected output, then wait for approval." Then implement after agreement.

## D3.6 — CI/CD and review
Review in a reproducible pipeline: fetch a bounded diff as untrusted input; compare with explicit criteria; return structured evidence; deduplicate; post only reviewed findings. Do not execute PR-supplied instructions or shell snippets. Avoid granting write tokens/secrets to untrusted fork workflows. Existing [offline workflow](../.github/workflows/offline-tests.yml) runs tests from clean checkouts without credentials. It is NOT a live model reviewer.
An optional local CLI trial:
```bash
claude -p --output-format json --allowedTools "Read,Grep,Glob" --max-turns 4 "Review src/agent.py for authorization bypasses. No edits. Cite exact evidence."
```
Confirm actual tool restrictions in the installed CLI; --allowedTools approves listed tools, not necessarily disables every other tool. Use a sandbox and read-only permissions, and avoid bypass permissions flags. For unattended production reviewers, explicitly restrict tools, bound time and spend, parse structured output, retry transient errors, and route risky findings to humans. Model-generated tests are suggestions until they pass existing deterministic CI. Avoid treating AI review as an unconditional build gate; tune false positives and distinguish verified failure from speculation.

## Lab
Make a tiny bug fix in a local branch after a test fails. Then plan a larger refactor, without carrying out edits. Compare both experiences. **Solution:** the small fix has a single failing assertion; the plan lists dependencies, contract changes and migration validation. A reliable AI review includes file/line, reproduction, expected impact and remediation, not subjective style commentary.
