# Original practice assessment

Not copied from Anthropic, not an exam dump. Choose one answer unless specified. First try without reading the answer key. Aim for 80% as an internal learning target, not a prediction of certification success.

## Domain 1
1. A model sends text plus two tool requests. What determines whether the host must execute tools? A) text length B) stop reason and typed tool blocks C) presence of punctuation D) model confidence
2. A parent has a large conversation; the analyst child must analyze a specific contract. What is most reliable? A) assume automatic history inheritance B) pass explicit contract excerpts, constraints and return schema C) give every tool D) rely on child guessing
3. A model attempts to update a repository without a required approval record. Where should enforcement live? A) prompt reminder B) temperature C) server-side gate before operation D) final summary
4. Two independent research queries each take 3 seconds. Why consider parallel dispatch? A) guaranteed accuracy B) lower potential latency C) removes cost D) no failure handling needed
5. A loop hits its max turn budget during tool execution. What should it report? A) complete B) incomplete with checkpoint C) fabricate response D) restart all writes
6. A reviewer needs to prevent destructive calls. Which hook timing helps? A) after output only B) after the write C) before tool use D) no hook
7. A resumed session was based on files changed since yesterday. What is best? A) assume unchanged B) refresh changed evidence or start from verified summary C) hide changes D) retry from old data indefinitely
8. A predictable extract-validate-route process has no dynamic exploration. Best design? A) fixed pipeline B) many autonomous agents C) unbounded tool loop D) free-form chat only

## Domain 2
9. The model confuses get_profile and search_profiles. First action? A) more similar tools B) sharpen tool names, boundaries and input formats C) longer chain of unrelated prompts D) remove schema
10. Which status should trigger a bounded retry if operation is safe? A) invalid ID B) permission denied C) temporary unavailable D) policy prohibits
11. Which is most appropriate for a static help document accessible by URI? A) write mutation B) resource C) permission token D) session fork
12. Synthesis worker repeatedly runs web search despite receiving verified sources. Best change? A) remove irrelevant search tool from specialist scope B) increase temperature C) provide more tools D) use vague prompt
13. In an MCP project file, API credentials should be: A) committed inline B) printed in logs C) referenced via environment or secure secret handling D) passed in user chat
14. To find files by extension and then search for a function name, prefer: A) Write then Bash B) Glob then Grep C) Edit then Write D) read every binary file

## Domain 3
15. Test conventions apply to multiple nested test folders. Where to place conditional conventions? A) repeated global prompts B) scoped rules with glob paths C) API key file D) commit metadata
16. One-line deterministic bug fix with failing test vs cross-service migration. Best pairing? A) always plan B) always execute C) direct for small fix, plan for migration D) no review
17. A reusable read-only inspection task should not flood main context. Best pattern? A) forked skill with explicit task and scoped agent B) paste all files C) disable tests D) give unrestricted shell
18. AI reviewer on a fork PR should not access secrets. Best choice? A) pass secrets to all forks B) only run restricted offline tests for untrusted PRs and isolate trusted model reviewer C) trust comments D) share write token
19. A teammate wants rules only for their own personal workflow. Where? A) project-wide forced rule B) user-scoped configuration C) public secret file D) source change
20. User asks for a vague new feature. What approach reduces rework? A) guess silently B) ask targeted clarifications and confirm acceptance tests C) implement all interpretations D) never test

## Domain 4
21. A document has subtotal but no total. Which schema value represents missing total? A) zero B) subtotal C) null D) random estimate
22. A model produces well-formed JSON containing an invented value. Best fix? A) schema alone B) verify source evidence and semantic validity, route unresolved cases C) longer output D) accept JSON
23. 5,000 independent documents have flexible deadlines. What is usually a better fit? A) synchronous one-at-a-time UI B) asynchronous batch with stable IDs C) merge all into one context D) one unbounded agent loop
24. A batch result returns 98 successes and 2 failures out of order. How to recover? A) redo all B) match custom IDs and selectively repair/retry failures C) assume position D) ignore failures
25. A review reports stylistic opinions as security problems. Best first adjustment? A) explicit inclusion/exclusion and severity examples B) more confidence adjectives C) longer report D) no criteria
26. To catch local bugs and integration mismatches in a large change, use: A) one vague prompt B) focused file reviews then independent integration pass C) reviews by file only D) accept generated code
27. Type error in generated amount field. Which feedback is useful? A) "try harder" B) source + previous output + validation error C) source removed D) invented replacement

## Domain 5
28. A report specialist times out, two others succeed. Best response? A) hide gap B) return partial findings and failed task/error metadata C) discard all successful results D) claim complete
29. Two dated reports disagree about adoption. Best synthesis? A) average B) choose higher C) retain attribution and investigate differences D) invent consensus
30. Aggregate accuracy hides poor performance on scanned documents. Best response? A) report aggregate only B) stratify by document type/field and route based on calibrated validation C) trust confidence D) remove all review
31. User requests human help, despite model confidence. Best action? A) refuse human B) honor escalation request C) automatically approve operation D) increase context
32. Long investigation contains lengthy tool output. Best strategy? A) preserve relevant facts and source IDs in compact versioned packets, retain originals B) delete all history C) paste full logs each turn D) store API keys in summary
33. To detect silent high-confidence errors, choose two: A) stratified audit sample B) separate held-out labeled calibration C) accept all high confidence D) judge on training examples only

[Answer key and explanations](answers.md)
