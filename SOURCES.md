# Sources and version notes

Checked 27 December 2026. The independent course explains and implements concepts in original examples; it does not reproduce the official guide's sample questions.

- [CCAR-F Exam Guide v1.1 (Nov 2026)](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf) — blueprint and assessment logistics.
- [Pearson VUE Claude Certification](https://www.pearsonvue.com/us/en/anthropic.html) — current credential names and eligibility.
- [Anthropic partner programme](https://www.anthropic.com/news/claude-partner-network) — programme context.
- [Messages API](https://platform.claude.com/docs/en/api/python/messages/create), [tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works), [parallel calls](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use).
- [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview), [Python reference](https://code.claude.com/docs/en/agent-sdk/python), [subagents](https://code.claude.com/docs/en/agent-sdk/subagents), [hooks](https://code.claude.com/docs/en/agent-sdk/hooks).
- [Claude Code instructions](https://code.claude.com/docs/en/memory), [skills](https://code.claude.com/docs/en/skills), [MCP configuration](https://code.claude.com/docs/en/mcp), [CLI flags](https://code.claude.com/docs/en/cli-reference).
- [Message Batches](https://platform.claude.com/docs/en/build-with-claude/batch-processing), [prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching).
- [MCP specification](https://modelcontextprotocol.io/specification), [Python SDK](https://github.com/modelcontextprotocol/python-sdk).

SDKs evolve: the older exam guide uses the name Task for the delegation tool; current Claude Code documentation uses Agent. Consult the installed version rather than blindly copying either name. The course uses the modern Agent name in live examples. API model IDs are intentionally configurable. Third-party integration examples were reviewed against documentation but are not claimed as live-tested. Offline implementations are pedagogical, not production-ready infrastructure.
