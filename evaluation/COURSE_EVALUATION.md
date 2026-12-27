# Independent CCAR-F course evaluation
**Review date:** 27 December 2026  
**Reference:** Claude Certified Architect – Foundations Exam Guide v1.1 (November 2026).  
**Status:** Offline instructional package verified; live and independent human review pending.

## Results
| Domain | Blueprint weight | Mapped objectives | Structural coverage |
|---|---:|---:|---:|
| Agent architecture | 27% | 7/7 | 100% |
| Tools and MCP | 18% | 5/5 | 100% |
| Claude Code | 20% | 6/6 | 100% |
| Prompting and output | 20% | 6/6 | 100% |
| Context and reliability | 15% | 6/6 | 100% |
| **Total** | **100%** | **30/30** | **100%** |

- Mechanical coverage checks: PASS (presence of objective headings and associated artifacts).
- Offline unit tests: PASS, 35/35, Python 3.12.16.
- Offline end-to-end demo: PASS, six demonstrations.
- Python syntax compilation: PASS.
- Offline release guardrails: PASS (credential-pattern and unsafe-configuration checks).
- Additional adversarial tests: PASS, 12 new cases.
- Local Markdown links: no missing targets.
- Practice assessment: 33 original questions and explanations.
- Six scenario build briefs: all mapped.
- GitHub Actions: defined for Python 3.10 and 3.12; not yet executed on GitHub.
- Live API, MCP, SDK and Claude Code configuration: NOT RUN.
- Independent learner and external subject matter expert review: NOT RUN.

## Qualitative author review (not a numeric accreditation score)
| Area | Finding | Remaining evidence |
|---|---|---|
| Blueprint | Complete structural mapping with specific examples | Independent check of technical depth and updated blueprint |
| Correctness | Deterministic gates, stop reasons, error handling and extraction feedback demonstrated | Live version compatibility, tool selection and real routing |
| Practicality | Standard-library core works without a subscription | Six project briefs require learner implementation of extensions |
| Beginner accessibility | Setup, analogies, code, expected results, progression and exercise solutions | Observe a true beginner completing lessons |
| Reliability | Negative-path tests, least privilege and provenance | Larger held-out dataset; actual model confidence calibration; injection evaluation |
| Publication | Readme, Apache 2.0 license, CI, sources, safe configuration | Actual GitHub CI run |

## Material limitations
- This is an independent learning resource, not an Anthropic-approved course; findings do not predict a certification result.
- Mapping presence is not equal to 100% knowledge mastery or full correctness.
- The live integrations were documentation-reviewed and syntax-compiled, not integration-tested; dependency ranges are not exact locks.
- Mock financial action state is in memory and does not implement durable production idempotency.
- Extraction uses small synthetic fixtures and substring evidence checks, not full semantic verification.
- Research orchestration shows error propagation but does not implement hard worker timeout/cancellation.
- The practice assessment is not a timed 60-item full mock exam; it is an original diagnostic.
- All certification logistics must be checked against the current official guide before registration.

## Recommendation
Suitable for release as an introductory independent, GitHub-ready course as authorized by the maintainer. Mark as a learning edition, not a validated production reference implementation. Do not claim exam readiness or official standards compliance from the automated checks alone. Follow evaluation/README.md to run live checks, obtain human assessments, and decide whether to meet the internal 85/100 release-quality threshold.
