# 06 · Readiness and study method

The exam is scenario-based. Optimize for reasoning and trade-offs, not a memorized phrase. It uses four of six scenario families, so cover all. The 720/1000 scaled score does not imply a 72% raw pass rate. The original assessments in this repository are for learning, not an official exam simulator.

## Readiness checklist
- [ ] Explain API tool messages and stop reasons without notes.
- [ ] Demonstrate policy-gated operation and duplicate prevention.
- [ ] Explain coordinator decomposition, isolated state and error propagation.
- [ ] Run the local MCP example in an approved sandbox; inspect tools and resources.
- [ ] Configure CLAUDE.md, rules and a scoped skill. Explain authorization boundaries.
- [ ] Design a safe code review pipeline with tests and no untrusted PR secrets.
- [ ] Force a schema, validate evidence, handle null and retry only bounded recoverable errors.
- [ ] Explain batch versus synchronous and failure handling by ID.
- [ ] Preserve provenance and review uncertain or missing data.
- [ ] Complete projects and practice test with at least 80% internal target twice, explaining every incorrect answer.

## Oral revision technique
For each scenario state (1) goal, (2) architecture choice, (3) failure mode, (4) control, (5) test and trade-off. E.g., safe customer service: choose agent for ambiguous needs, deterministic backend for approval, stable IDs and bounded retries, preserve partial results. Explain why a prompt alone is inadequate.

## Timing
Weeks 1–6 study, practice and revise, then complete projects and assessments. For complete newcomers, additional Python, Git and practical API experience may take months. The guide's typical candidate has about six months of hands-on experience. Check eligibility through the partner programme and current guide before booking.
