"""Helpers for decision routing, retry and context management."""
import time
from collections import defaultdict

def retry_transient(action, attempts=3, delay=0.01, sleep=time.sleep):
    for i in range(attempts):
        result = action()
        if result.get("ok") or result.get("errorCategory") != "transient" or not result.get("isRetryable"):
            return result
        if i < attempts - 1:
            sleep(delay * (2 ** i))
    return result if attempts else {"ok": False, "errorCategory": "validation", "description": "No attempts"}

def route_review(record, calibrated_threshold=0.95):
    # Confidence is assumed calibrated on labeled validation data, not a raw model score.
    if record.get("policy_gap") or record.get("requested_human") or record.get("missing_fields"):
        return "human"
    confidence = record.get("calibrated_confidence")
    return "auto" if isinstance(confidence, (int, float)) and calibrated_threshold <= confidence <= 1 else "human"

def accuracy_by_segment(rows):
    data = defaultdict(list)
    for row in rows:
        data[(row["document_type"], row["field"])].append(bool(row["correct"]))
    return {k: {"n": len(v), "accuracy": sum(v)/len(v)} for k, v in data.items()}

def fact_packet(raw):
    # Keep evidence and identifiers, drop irrelevant large bodies.
    return {k: raw[k] for k in ("case_id", "verified", "facts", "source_ids", "uncertainties") if k in raw}
