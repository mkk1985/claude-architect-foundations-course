"""Optional Agent SDK delegation example. Run only in course folder."""
import asyncio, os
from pathlib import Path

async def main():
    from claude_agent_sdk import query, ClaudeAgentOptions, AgentDefinition
    # No filesystem/network tools are needed for this synthetic prompt.
    options = ClaudeAgentOptions(
        model=os.environ["ANTHROPIC_MODEL"],
        cwd=str(Path(__file__).resolve().parents[1]),
        tools=["Agent"], allowed_tools=["Agent"], max_turns=6,
        max_budget_usd=0.25, strict_mcp_config=True, setting_sources=[],
        agents={"analyst": AgentDefinition(description="Check synthetic evidence",
                   prompt="Return a claim, exact supporting excerpt, source identifier and uncertainty. Do not invent data.",
                   tools=[])})
    async for message in query(prompt="Delegate this self-contained source to analyst: Report A says 32% adoption in June. Ask for source attribution, then summarize uncertainty.", options=options):
        print(type(message).__name__, str(message)[:800])

if __name__ == "__main__": asyncio.run(main())
