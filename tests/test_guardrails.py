"""Negative-path checks. Synthetic data only, no external effects."""
import unittest
from src.agent import Session, execute, agent_loop, ScriptedModel, call
from src.extract import extract_with_feedback, validate
from src.reliability import route_review

def reply(*calls):
    return {"stop_reason": "tool_use", "content": list(calls)}

class TestGuardrails(unittest.TestCase):
    def test_identity_from_source_not_tool_argument(self):
        s = Session("untrusted")
        self.assertFalse(execute(s, "verify_session", {"customer_id":"C-1"})["ok"])
        self.assertFalse(execute(s, "verify_session", {})["ok"])
        self.assertFalse(execute(s, "request_credit", {"order_id":"O-100"})["ok"])

    def test_unknown_write_tool_denied(self):
        s = Session("C-1", True)
        self.assertFalse(execute(s, "transfer_real_funds", {"order_id":"O-100"})["ok"])
        self.assertEqual(s.completed, {})

    def test_argument_injection_denied(self):
        s = Session("C-1", True)
        self.assertFalse(execute(s, "request_credit", {"order_id":"O-100","amount":1,"verified":True})["ok"])
        self.assertEqual(s.completed, {})

    def test_duplicate_tool_id_rejected_before_write(self):
        s = Session("C-1", True)
        out = agent_loop(ScriptedModel([reply(call("request_credit","same",{"order_id":"O-100"}),
                  call("lookup_order","same",{"order_id":"O-100"}))]), "x", s)
        self.assertEqual(out["reason"], "invalid_tool_calls")
        self.assertEqual(s.completed, {})

    def test_malformed_batch_rejected_before_write(self):
        s = Session("C-1", True)
        out = agent_loop(ScriptedModel([reply(call("request_credit","first",{"order_id":"O-100"}),
                      {"type":"tool_use","name":"lookup_order"})]),"x",s)
        self.assertEqual(out["reason"],"invalid_tool_calls")
        self.assertEqual(s.completed,{})

    def test_inconsistent_end_turn(self):
        s=Session("C-1",True)
        out=agent_loop(ScriptedModel([{"stop_reason":"end_turn","content":[call("request_credit","x",{"order_id":"O-100"})]}]),"x",s)
        self.assertEqual(out["status"],"incomplete")
        self.assertEqual(s.completed,{})

    def test_malformed_response(self):
        self.assertEqual(agent_loop(ScriptedModel([None]),"x",Session("C-1"))["reason"],"invalid_response")

    def test_no_tool_calls(self):
        self.assertEqual(agent_loop(ScriptedModel([reply()]),"x",Session("C-1"))["reason"],"missing_tool_calls")

    def test_max_budget_circuit_breaker(self):
        self.assertEqual(agent_loop(ScriptedModel([]),"x",Session("C-1"),100000)["reason"],"invalid_budget")

    def test_invalid_decimal(self):
        for amount in ("1e9", "NaN", "-2", "1.005"):
            record={"receipt_id":"R-1","currency":"USD","currency_detail":None,
                    "total":amount,"evidence":amount}
            self.assertTrue(validate(record, f"Receipt R-1: USD {amount}"))

    def test_unsupported_claim_review(self):
        source="Receipt R-2: USD, total not printed"
        invented={"receipt_id":"R-2","currency":"USD","currency_detail":None,"total":"10.00","evidence":"USD 10.00"}
        self.assertEqual(extract_with_feedback(lambda s,f:invented, source)["status"],"review")

    def test_policy_gap_overrides_confidence(self):
        self.assertEqual(route_review({"policy_gap":True,"calibrated_confidence":1}),"human")

if __name__ == "__main__": unittest.main()
