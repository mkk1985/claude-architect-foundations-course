"""A small synchronous client-tool loop and deterministic policy boundary."""
from dataclasses import dataclass, field
import json

@dataclass
class Session:
    # Supplied by trusted application authentication, not a model argument.
    customer_id: str
    verified: bool = False
    completed: dict = field(default_factory=dict)

ORDERS = {"O-100": {"customer_id": "C-1", "amount": 35},
          "O-200": {"customer_id": "C-2", "amount": 120},
          "O-300": {"customer_id": "C-1", "amount": 110}}

def error(category, description, retryable=False):
    return {"ok": False, "errorCategory": category,
            "isRetryable": retryable, "description": description}

TOOL_SPECS = [
    {"name": "verify_session", "description": "Confirm authenticated session before reading or changing order records. Requires no argument.",
     "input_schema": {"type": "object", "properties": {}, "additionalProperties": False}},
    {"name": "lookup_order", "description": "Read a single order by exact O-NNN ID for verified session. Does not issue store credit.",
     "input_schema": {"type": "object", "properties": {"order_id": {"type": "string"}},
                      "required": ["order_id"], "additionalProperties": False}},
    {"name": "request_credit", "description": "Simulate full credit for a verified customer's order under $50. For higher value create review instead. No real funds are moved.",
     "input_schema": {"type": "object", "properties": {"order_id": {"type": "string"}},
                      "required": ["order_id"], "additionalProperties": False}},
]

def execute(session, name, args):
    if not isinstance(args, dict):
        return error("validation", "Arguments must be an object")
    if name == "verify_session" and args == {}:
        session.verified = session.customer_id in {"C-1", "C-2"}
        return {"ok": True, "verified": True} if session.verified else error("permission", "Session not verified")
    if name not in {"lookup_order", "request_credit"} or set(args) != {"order_id"} or not isinstance(args.get("order_id"), str):
        return error("validation", "Unknown tool or invalid arguments")
    if not session.verified:
        return error("permission", "Verify authenticated session first")
    order = ORDERS.get(args["order_id"])
    if not order or order["customer_id"] != session.customer_id:
        return error("permission", "Order unavailable to this session")
    if name == "lookup_order":
        return {"ok": True, "order_id": args["order_id"], "amount": order["amount"]}
    if order["amount"] >= 50:
        return error("business", "Human approval required for credit of $50 or more")
    # In production use a DB-backed unique idempotency key and atomic transaction.
    key = (session.customer_id, args["order_id"])
    if key not in session.completed:
        session.completed[key] = {"ok": True, "status": "simulated_credit", "amount": order["amount"]}
    return session.completed[key]

def agent_loop(send, user_text, session, max_steps=8):
    """send(messages) returns dict with stop_reason and content.
    max_steps is a circuit breaker, NOT a successful completion signal.
    """
    messages = [{"role": "user", "content": user_text}]
    seen_ids = set()
    if not isinstance(max_steps, int) or isinstance(max_steps, bool) or not 0 <= max_steps <= 32:
        return {"status": "incomplete", "reason": "invalid_budget", "messages": messages}
    for _ in range(max_steps):
        reply = send(messages)
        if not isinstance(reply, dict) or not isinstance(reply.get("content"), list):
            return {"status": "incomplete", "reason": "invalid_response", "messages": messages}
        blocks = reply["content"]
        reason = reply.get("stop_reason")
        if any(not isinstance(b, dict) or not isinstance(b.get("type"), str) for b in blocks):
            return {"status": "incomplete", "reason": "invalid_blocks", "messages": messages}
        if any(b["type"] == "text" and not isinstance(b.get("text"), str) for b in blocks):
            return {"status": "incomplete", "reason": "invalid_text", "messages": messages}
        if reason == "end_turn" and any(b["type"] == "tool_use" for b in blocks):
            return {"status": "incomplete", "reason": "inconsistent_stop_reason", "messages": messages}
        if reason == "end_turn":
            return {"status": "complete", "text": " ".join(b["text"] for b in blocks if b["type"] == "text"), "messages": messages}
        if reason != "tool_use":
            return {"status": "incomplete", "reason": reason, "messages": messages}
        calls = [b for b in blocks if b["type"] == "tool_use"]
        if not calls:
            return {"status": "incomplete", "reason": "missing_tool_calls", "messages": messages}
        # Validate every call before any operation; a malformed batch cannot partially mutate state.
        ids = [c.get("id") for c in calls]
        if (len(calls) > 8 or any(not isinstance(i, str) or not i for i in ids)
                or len(set(ids)) != len(ids) or any(i in seen_ids for i in ids)
                or any(not isinstance(c.get("name"), str) or not isinstance(c.get("input"), dict) for c in calls)):
            return {"status": "incomplete", "reason": "invalid_tool_calls", "messages": messages}
        seen_ids.update(ids)
        messages.append({"role": "assistant", "content": blocks})
        results = []
        for call in calls:
            outcome = execute(session, call["name"], call["input"])
            results.append({"type": "tool_result", "tool_use_id": call["id"],
                            "content": json.dumps(outcome), "is_error": not outcome["ok"]})
        messages.append({"role": "user", "content": results})
    return {"status": "incomplete", "reason": "step_budget", "messages": messages}

class ScriptedModel:
    """Offline scripted replies; tests the application, not model intelligence."""
    def __init__(self, replies):
        self.replies = iter(replies)
    def __call__(self, messages):
        return next(self.replies)

def call(name, call_id, args):
    return {"type": "tool_use", "id": call_id, "name": name, "input": args}
