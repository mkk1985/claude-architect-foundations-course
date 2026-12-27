# 04 · Prompt engineering and structured output (20%)

**Estimated time:** 10–13 hours. **Objectives:** D4.1–D4.6. The goal is reliable application behavior, not clever phrasing.

## D4.1 — Precise criteria
Bad: "Review this code very carefully." Better: "Report a finding only if a concrete input causes incorrect output, a permission bypass, data loss or secret disclosure. Cite changed file and line, triggering input, impact and suggested regression test. Omit formatting and naming opinions. If evidence is missing, state uncertainty."
Define severity by measurable impact, e.g. high: unauthorized access or destructive loss; medium: reproducible wrong result with limited scope. Evaluate categories; if a noisy category harms trust, disable it until repaired. Do not replace evidence with a vague confidence threshold.

## D4.2 — Few-shot examples
Examples teach boundary decisions and output consistency. Include contrasting cases that look similar:
```text
Input: Receipt R-1, total USD 0.00
Output: total="0.00", evidence="USD 0.00"
Input: Receipt R-2, USD, total obscured
Output: total=null, evidence=null
Input: Receipt R-3, subtotal USD 5.00 only
Output: total=null, evidence=null
```
Use diverse source formats, including tables, narrative data and absence. Test on held-out documents rather than only examples used in the prompt. Too many examples waste context and may overfit. Separate untrusted source text from system instructions.

## D4.3 — Structured output
A valid-looking JSON string isn't sufficient. Force a named extraction tool with an input schema, retrieve its tool_use input, validate it in application code. Newer APIs also support schema-constrained structured responses; check compatibility and constraints. The learning example uses the blueprint's tool-based pattern. A schema restricts shape, not factual accuracy. Use required nullable fields when absence is meaningful; use enum other plus detail for unknown categories.
```python
from src.extract import validate
source = "Receipt R-19: total USD 25.00"
record = {"receipt_id":"R-19","currency":"USD","currency_detail":None,"total":"25.00","evidence":"USD 25.00"}
print(validate(record, source))
```
Expected: [] (no validation errors). Open [SCHEMA](../src/extract.py). Note decimal strings prevent floating-point representation problems. In real extraction, support locale-aware numbers, currency codes, page offsets and normalized evidence; the toy validator does substring checks, not full semantic verification.

## D4.4 — Validation feedback and retry
First validate type/format/range; then validate semantic constraints and evidence. When recoverable, send the original source, failed extraction and exact error to a new attempt. Bound retries; if facts are absent ask for human review, not fabrication. Preserve error counts by field.
```mermaid
flowchart TD
    D[Document] --> E[Extraction]
    E --> V{Valid and evidence-backed?}
    V -->|Yes| Q{Critical field absent?}
    Q -->|No| S[Validated record]
    Q -->|Yes| H[Human review]
    V -->|No, recoverable| F[Specific error feedback]
    F --> E
    V -->|No, budget exhausted| H
```
Run `python -m examples.demo`. Check `extract_with_feedback`; a missing total routes to review even if schema valid. Optional `python -m examples.live_extraction` uses the real API, may incur charges.

## D4.5 — Batches and latency
Synchronous calls fit real-time interactions; asynchronous Message Batches suit independent documents with flexible turnaround. Generate unique stable custom_id values; submit, poll status, retrieve by ID, not result order. Handle errored, canceled and expired items separately. Retry only affected IDs after correcting input, respecting deadlines. Batch discounts and completion windows may change; check documentation. A task with a deadline of 2 seconds isn't a suitable batch job. Prompt caching can reduce repeat prefix cost and latency; place stable instructions/tool definitions before variable document content, and keep prefixes identical. Caching doesn't preserve conversational memory or guarantee relevant retrieval. Enable only after measuring real usage and minimum sizes.
Optional dry-run: `python -m examples.live_batch`. Real submit: `python -m examples.live_batch --submit`; save returned batch ID and use `--retrieve BATCH_ID` later. This example demonstrates request lifecycle, not full extraction; add per-ID validation before processing output.

## D4.6 — Independent review and multiple passes
Self-review can anchor on the same assumptions. A fresh reviewer, isolated from generation reasoning, can evaluate independently using the source and rubric. For many files, run per-file passes for local issues and a single integration pass for broken interfaces/data flow. Aggregate and deduplicate by location and rule. Use calibrated confidence only as a signal for review, not truth; verify findings with tests. Code: [review.py](../src/review.py).
Exercise: create two worker functions, one flags nonexistent exception handling in a changed file and one finds a genuine cross-file contract mismatch. Record concrete evidence, remove false positives, then deduplicate. **Solution outline:** per-file result includes path/line/rule/evidence, integration compares producer/consumer types, final merge retains distinct verified problems.

## Lab
Use fixtures/receipts.json. Add a mock generator that first returns a wrong type then repairs it when feedback is supplied. Run unit tests. Create another source with a missing total and verify it goes to review. **Solution:** see TestExtraction.test_repair and test_missing. Extend validation to verify that evidence identifies the total rather than merely matching a subtotal.
