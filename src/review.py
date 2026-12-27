"""Deterministic review orchestration; worker can be model-backed or simulated."""
def review_changes(changes, review_file, review_integration):
    local = {path: review_file(path, diff) for path, diff in changes.items()}
    # New reviewer receives a bounded evidence packet and all changed interfaces.
    cross = review_integration(changes, local)
    findings = [f for group in local.values() for f in group] + cross
    seen, unique = set(), []
    for f in findings:
        key = (f["path"], f["line"], f["rule"])
        if key not in seen:
            seen.add(key)
            unique.append(f)
    return unique
