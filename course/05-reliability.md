# 05 · Context management and reliability (15%)

**Estimated time:** 9–11 hours. **Objectives:** D5.1–D5.6. A production system needs correct behavior under uncertainty, errors and changing context.

## D5.1 — Preserve essential context
A long context window is not an unlimited or perfect memory. Critical facts can become buried. Maintain a structured packet with authenticated identity reference, user goals, decisions, constraints, sources and unsolved needs. Trim verbose tool payloads to relevant facts while retaining IDs and original evidence locations. Put key instructions prominently, organize related material, and recap critical constraints near the final task. Never use summaries as substitutes for exact analytics or legal evidence. A summary can lose detail; retain retrievable original documents.
```python
from src.reliability import fact_packet
print(fact_packet({"case_id":"X-1","verified":True,"facts":["credit requires approval"],"body":"huge irrelevant payload"}))
```
Expected: case_id, verified, facts only. In a real application verified comes from trusted state, not a text summary. Version the packet and refresh stale facts. Use scratchpads for investigation findings; never store credentials there.

## D5.2 — Escalation and ambiguity
Escalate if a human is explicitly requested, identity/policy is unclear, a high-impact action needs approval, or repeated attempts cannot progress. Do not escalate every low-confidence but resolvable issue; ask a targeted clarifying question if the answer affects safe action. Decompose multi-concern requests and resolve independent portions while escalating the risky one.
Example: "My account has a missing order and I want a large credit." The low-risk lookup may proceed after identity check, while the credit is routed to review. Report which parts succeeded, failed or remain pending. Use clear thresholds and examples, and enforce high-impact boundaries in code.

## D5.3 — Error propagation
Local attempts recover temporary failures using bounded exponential backoff and jitter (example uses tiny deterministic delays for tests). Never retry permission/business rejection blindly. A failed specialist returns attempted task, error category, retry status and partial evidence; the coordinator can proceed with a caveat or assign a substitute. Do not discard the entire report because one independent source is unavailable. For write retries, use durable idempotency and check previous outcome.
```python
from src.reliability import retry_transient
attempts = iter([{"ok":False,"errorCategory":"transient","isRetryable":True},{"ok":True}])
print(retry_transient(lambda: next(attempts)))
```
Expected: {'ok': True}. The example is not a general HTTP retry client. Handle rate-limit hints, timeouts, deadlines and cancellation in production.

## D5.4 — Large codebase exploration
Start with a map: directory layout, dependency graph, tests, entrypoints. Delegate bounded queries to Explore or scoped agents; return short findings and evidence, not entire files. Save scratchpad notes with file path/line and revision hash, refresh if changed. Inject verified summaries into subsequent phases; split investigations instead of packing all raw results into one long context. Keep central coordinator responsible for integration and contradictions.

## D5.5 — Human review and confidence calibration
A model's confidence may be uncalibrated. Measure against labeled held-out examples, by document type and field, and choose thresholds based on error costs. If an overall accuracy of 98% hides a 60% rate for scanned receipts, automation should not be generalized. Use stratified random audits of high-confidence records to find hidden failure modes, not just low-confidence review. Review important absent fields and policy gaps regardless of confidence. Track precision (correct accepted findings / accepted findings), recall (correctly found positives / true positives), subgroup counts, and cost/latency.
```python
from src.reliability import accuracy_by_segment, route_review
print(accuracy_by_segment([{"document_type":"scan","field":"total","correct":False},
                           {"document_type":"digital","field":"total","correct":True}]))
print(route_review({"calibrated_confidence":.99,"requested_human":True}))
```
Expected scan accuracy 0, digital 1, then human. These two points are not a statistically useful calibration dataset. Production requires enough labeled examples per segment and independent holdout, periodic evaluation and drift monitoring.

## D5.6 — Provenance and uncertainty
Every claim should carry source identity, exact supporting evidence, publication date and limitations. Distinct findings with conflicting values are not automatically averaged. Compare definitions, periods and populations; preserve both if unresolved. Separate established findings from disputed ones and identify gaps. Render numerical comparisons as tables and narrative findings as prose when appropriate. See `Finding` and `synthesize` in research.py.
Exercise: create two findings reporting different adoption rates for the same quarter. Annotate the source and collection method and report conflict without choosing unverified winner. **Solution:** retain both, describe differing survey scope, ask for independent data to reconcile.

## Production readiness beyond the exam
Use rate limits, request tracing, secret rotation, cost and latency dashboards, canary evaluation, prompt/model version tracking, application-level access control and privacy review. Test injection, invalid inputs, duplicate actions, tool outage, truncated response, empty evidence, conflicting sources and escalation. Do not log sensitive raw outputs. Monitor quality by task and maintain rollback.
