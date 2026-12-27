from src.agent import Session, ScriptedModel, agent_loop, call
from src.research import Finding, coordinate, synthesize
from src.extract import extract_with_feedback
from src.reliability import route_review, accuracy_by_segment
from src.review import review_changes

def main():
    model = ScriptedModel([
        {"stop_reason": "tool_use", "content": [call("verify_session", "t1", {})]},
        {"stop_reason": "tool_use", "content": [call("lookup_order", "t2", {"order_id": "O-100"})]},
        {"stop_reason": "tool_use", "content": [call("request_credit", "t3", {"order_id": "O-100"})]},
        {"stop_reason": "end_turn", "content": [{"type": "text", "text": "Training simulation: credit recorded."}]},
    ])
    print("1. AGENT:", agent_loop(model, "Can I get credit for O-100?", Session("C-1"))["text"])
    tasks = {"policy": {"topic": "recycling"}, "report": {"topic": "recycling"}}
    workers = {"policy": lambda task: [Finding("Target 40%", "Target 40%", "Synthetic policy", "2026-01-01")],
               "report": lambda task: [Finding("Actual 32%", "Actual 32%", "Synthetic report", "2026-06-01")]}
    print("2. RESEARCH:\n" + synthesize(coordinate(tasks, workers)))
    source = "Receipt R-19: total USD 25.00"
    record = {"receipt_id": "R-19", "currency": "USD", "currency_detail": None, "total": "25.00", "evidence": "USD 25.00"}
    print("3. EXTRACTION:", extract_with_feedback(lambda s, feedback: record, source))
    print("4. REVIEW:", route_review({"calibrated_confidence": .97, "policy_gap": True}))
    print("5. METRICS:", accuracy_by_segment([{"document_type":"receipt","field":"total","correct":True}]))
    print("6. CODE REVIEW:", review_changes({"src/a.py": "+ new"}, lambda p,d: [], lambda c,l: []))

if __name__ == "__main__": main()
