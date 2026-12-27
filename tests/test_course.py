import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from src.agent import Session, execute, agent_loop, ScriptedModel, call, error
from src.extract import validate, extract_with_feedback
from src.research import Finding, coordinate, synthesize, save_manifest
from src.reliability import retry_transient, route_review, accuracy_by_segment, fact_packet
from src.review import review_changes

class TestAgent(unittest.TestCase):
    def test_verify_required(self): self.assertFalse(execute(Session("C-1"), "lookup_order", {"order_id":"O-100"})["ok"])
    def test_ownership(self):
        s=Session("C-1",True)
        self.assertFalse(execute(s,"lookup_order",{"order_id":"O-200"})["ok"])
    def test_credit_policy(self):
        s=Session("C-1",True)
        self.assertEqual(execute(s,"request_credit",{"order_id":"O-300"})["errorCategory"],"business")
    def test_duplicate(self):
        s=Session("C-1",True)
        a=execute(s,"request_credit",{"order_id":"O-100"}); b=execute(s,"request_credit",{"order_id":"O-100"})
        self.assertEqual(a,b); self.assertEqual(len(s.completed),1)
    def test_invalid(self): self.assertEqual(execute(Session("C-1"),"lookup_order",{})["errorCategory"],"validation")
    def test_loop(self):
        replies=[{"stop_reason":"tool_use","content":[call("verify_session","id1",{})]},
                 {"stop_reason":"tool_use","content":[call("lookup_order","id2",{"order_id":"O-100"})]},
                 {"stop_reason":"end_turn","content":[{"type":"text","text":"Done"}]}]
        out=agent_loop(ScriptedModel(replies),"Check order",Session("C-1"))
        self.assertEqual(out["status"],"complete"); self.assertEqual(out["messages"][2]["content"][0]["tool_use_id"],"id1")
    def test_truncated(self):
        self.assertEqual(agent_loop(ScriptedModel([{"stop_reason":"max_tokens","content":[]}]),"x",Session("C-1"))["status"],"incomplete")
    def test_budget(self):
        self.assertEqual(agent_loop(ScriptedModel([]),"x",Session("C-1"),0)["reason"],"step_budget")
    def test_parallel_ids(self):
        replies=[{"stop_reason":"tool_use","content":[call("verify_session","a",{}),call("lookup_order","b",{"order_id":"O-100"})]},
                 {"stop_reason":"end_turn","content":[]}]
        out=agent_loop(ScriptedModel(replies),"x",Session("C-1"))
        self.assertEqual([r["tool_use_id"] for r in out["messages"][2]["content"]],["a","b"])

class TestExtraction(unittest.TestCase):
    source="Receipt R-19 Total USD 25.00"
    def good(self): return {"receipt_id":"R-19","currency":"USD","currency_detail":None,"total":"25.00","evidence":"USD 25.00"}
    def test_valid(self): self.assertEqual(validate(self.good(),self.source),[])
    def test_nan(self):
        r=self.good();r["total"]="NaN"; self.assertTrue(validate(r,self.source))
    def test_hallucination(self):
        r=self.good();r["total"]="99"; self.assertTrue(validate(r,self.source))
    def test_missing(self):
        r=self.good();r.update(total=None,evidence=None)
        self.assertEqual(extract_with_feedback(lambda s,f:r,self.source)["status"],"review")
    def test_repair(self):
        def gen(s,f):
            return self.good() if f else {}
        self.assertEqual(extract_with_feedback(gen,self.source)["status"],"validated")
    def test_failure(self): self.assertEqual(extract_with_feedback(lambda s,f:{},self.source)["status"],"review")

class TestReliability(unittest.TestCase):
    def test_partial(self):
        def fail(t): raise TimeoutError()
        report=coordinate({"one":{"query":"q"},"two":{"query":"q"}},{"one":lambda t:[Finding("A","A","doc","2026-01-01")],"two":fail})
        self.assertIn("two", report["coverage_gaps"]); self.assertIn("[doc;",synthesize(report))
        with TemporaryDirectory() as d:
            save_manifest(Path(d)/"r.json",report); self.assertTrue((Path(d)/"r.json").exists())
    def test_retry(self):
        items=iter([error("transient","timeout",True),{"ok":True}])
        self.assertTrue(retry_transient(lambda:next(items),sleep=lambda _:None)["ok"])
    def test_nonretry(self):
        count=[]
        def f(): count.append(1);return error("permission","blocked")
        retry_transient(f,sleep=lambda _:None);self.assertEqual(len(count),1)
    def test_human(self): self.assertEqual(route_review({"calibrated_confidence":.99,"requested_human":True}),"human")
    def test_auto(self): self.assertEqual(route_review({"calibrated_confidence":.99}),"auto")
    def test_segments(self):
        m=accuracy_by_segment([{"document_type":"a","field":"x","correct":False},{"document_type":"b","field":"x","correct":True}])
        self.assertEqual(m[("a","x")]["accuracy"],0)
    def test_trim(self): self.assertNotIn("body",fact_packet({"case_id":1,"body":"a"*10000}))
    def test_review_dedupe(self):
        f={"path":"x","line":2,"rule":"authorization"}
        self.assertEqual(review_changes({"x":"diff"},lambda p,d:[f],lambda c,l:[f]),[f])

if __name__ == "__main__": unittest.main()
