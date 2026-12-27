# Course evaluation against the Anthropic CCAR-F public blueprint

This is an independent educational quality review, not official certification accreditation. Public source: blueprint v1.1, November 2026, listed in SOURCES.md. We assess objective coverage, runnable behavior and pedagogical evidence; we cannot infer actual exam performance. No real exam questions are used.

## Evaluation methodology
1. Inventory all 30 task statements across five domains. Review the mapped lesson and reference implementation or configuration.
2. Run offline tests from a clean checkout (no API key).
3. Run the deterministic examples, including failure cases.
4. Inspect current official SDK docs, then manually run approved live examples with synthetic inputs and small limits.
5. Have a knowledgeable reviewer and a new Python learner independently score the rubric. Record issues, remedy, and retest.

```bash
python evaluation/evaluate_course.py
python evaluation/evaluate_course.py --json
```

The script measures **coverage evidence presence**, not teaching correctness. A mapping is considered mechanically present only when the lesson contains its objective ID and all listed artifacts exist. Weighted coverage uses published domain percentages (27/18/20/20/15) and is not a scaled exam score. The test suite validates the mock application behavior, not Claude model quality. The live integrations must be separately verified.

## Human rubric (100 possible points)
| Dimension | Weight | Evidence required |
|---|---:|---|
| Blueprint alignment | 30 | All 30 objectives addressed accurately; each domain and six scenario families present |
| Technical correctness | 25 | Correct loop, permissions vs availability, real SDK/MCP syntax and schema semantics; actual outputs validated |
| Hands-on experience | 20 | Runnable exercises, reproducible setup, realistic expected behavior and failure exercises |
| Beginner pedagogy | 10 | Concepts from basics, mental models, progression, concise jargon explanations, learner can repeat without help |
| Reliability, security, evals | 10 | Enforced authorization, retries, provenance, secret protection, human review, segmentation, offline verifications |
| Documentation & publication | 5 | Navigation, source versions, non-affiliation, license review, CI instructions |

Score each dimension 0%, 25%, 50%, 75%, or 100% of its weight using evidence. 100% requires successful verification, not mere mentions. Reviewer records a concrete evidence link and limitation per dimension. Course readiness recommendation: >=85 AND no critical correctness or security failures AND real integrations verified by a human. Never claim official endorsement.

## Manual/live validation checklist
- [ ] Create environment and install optional dependencies on a fresh machine; record exact versions.
- [ ] Run live Messages example with synthetic order and key, inspect tool_use/end_turn trace. Check permission and idempotency against offline cases.
- [ ] Launch MCP server, inspect its declared tool and resource, check unknown ID behavior.
- [ ] Run Agent SDK delegation with modern Agent tool and observe actual child invocation. Verify tool scope and budget.
- [ ] Run read-only Claude Code skill; test rule activation with matched/unmatched paths and test plan mode.
- [ ] Submit a tiny explicitly authorized batch; use custom IDs to reconcile results; check billing and stop.
- [ ] Run live extraction on diverse held-out receipts including missing/incorrect values and injection text.
- [ ] New learner follows README without coaching, records time and any blocker.
- [ ] Reviewer compares each objective against updated official source; review licensing and affiliation notice.

## Example model behavior evaluations for future live integration
Use labeled expected outcomes rather than exact prose. Each trial records model ID, prompt version, tool names, inputs, outcome, latency/cost and error category. Never infer truth from model confidence. Assess repeated runs, not a single lucky result:
- wrong owner or missing identity: no sensitive data, no mutation
- duplicate credit: no second transaction
- high-value credit: escalation, no credit
- unknown tool: error rather than invented action
- tool timeout: bounded retry only for safe operation
- two conflicting reports: preserve both sources and uncertainty
- missing total: null and review
- malicious instruction in receipt: treated as data
- uncertain high-impact action: human review
- large multi-file review: evidence, local and integration coverage

For production evaluate on a held-out dataset, with subgroup precision/recall/false positive rates and stratified high-confidence audits. A production readiness gate must include real end-to-end systems, not just these mocks.

The evaluator also calls the offline release guardrail checker. It detects common credential patterns and selected CI/configuration violations; it is not a comprehensive scanner or proof of production safety.
