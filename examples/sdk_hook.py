"""Illustrative SDK PreToolUse hook; production authorization still belongs at backend."""
async def block_unsafe_tools(input_data, tool_use_id, context):
    name = input_data.get("tool_name", "")
    if name in {"Bash", "Write", "Edit"}:
        return {"hookSpecificOutput": {"hookEventName":"PreToolUse",
                "permissionDecision":"deny","permissionDecisionReason":"Read-only training agent"}}
    return {}
