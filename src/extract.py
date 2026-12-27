"""Field extraction contracts, validation feedback and human review."""
from decimal import Decimal, InvalidOperation
import re

SCHEMA = {
    "type": "object", "additionalProperties": False,
    "properties": {
        "receipt_id": {"type": "string"},
        "currency": {"type": "string", "enum": ["USD", "INR", "other", "unknown"]},
        "currency_detail": {"type": ["string", "null"]},
        "total": {"type": ["string", "null"], "description": "Exact decimal string, or null if absent."},
        "evidence": {"type": ["string", "null"], "description": "Verbatim supporting text for total, or null."},
    },
    "required": ["receipt_id", "currency", "currency_detail", "total", "evidence"]
}

def validate(record, source):
    errors = []
    if not isinstance(source, str):
        return ["Source must be text"]
    if not isinstance(record, dict) or set(record) != set(SCHEMA["required"]):
        return ["Unexpected or missing fields"]
    if not isinstance(record["receipt_id"], str) or not record["receipt_id"] or record["receipt_id"] not in source:
        errors.append("receipt_id must appear in source")
    if record["currency"] not in ("USD", "INR", "other", "unknown"):
        errors.append("Unsupported currency category")
    detail = record["currency_detail"]
    if record["currency"] == "other":
        if not isinstance(detail, str) or not detail or detail not in source:
            errors.append("Other currency requires source-backed detail")
    elif detail is not None:
        errors.append("currency_detail must be null unless currency is other")
    if record["currency"] in ("USD", "INR") and record["currency"] not in source:
        errors.append("currency must be supported by source")
    total, evidence = record["total"], record["evidence"]
    if total is None:
        if evidence is not None: errors.append("Missing total requires null evidence")
    else:
        try:
            if not isinstance(total, str) or not re.fullmatch(r"[0-9]+(?:\.[0-9]{1,2})?", total): raise InvalidOperation
            number = Decimal(total)
            if not number.is_finite() or number < 0: raise InvalidOperation
        except (InvalidOperation, ValueError):
            errors.append("total must be a finite non-negative decimal string")
        if not isinstance(evidence, str) or not evidence or evidence not in source or not isinstance(total, str) or total not in evidence:
            errors.append("total requires verbatim evidence containing the value")
    return errors

def extract_with_feedback(generate, source, attempts=3):
    """generate(source, feedback) returns a structured dict. Retry only validation."""
    feedback = None
    for _ in range(attempts):
        candidate = generate(source, feedback)
        errors = validate(candidate, source)
        if not errors:
            status = "review" if candidate["total"] is None or candidate["currency"] in ("other", "unknown") else "validated"
            return {"status": status, "record": candidate}
        feedback = {"previous": candidate, "errors": errors}
    return {"status": "review", "feedback": feedback}
