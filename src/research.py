"""Coordinator, explicit handoffs, partial failures and evidence provenance."""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass
from pathlib import Path
import json

@dataclass(frozen=True)
class Finding:
    claim: str
    evidence: str
    source: str
    date: str

def coordinate(tasks, workers):
    """tasks: {worker_name: explicit task dict}. No inherited conversation."""
    results, gaps = {}, {}
    with ThreadPoolExecutor(max_workers=min(4, max(1, len(tasks)))) as pool:
        futures = {name: pool.submit(workers[name], task.copy()) for name, task in tasks.items()}
        for name, future in futures.items():
            try:
                findings = future.result()
                results[name] = [asdict(item) for item in findings]
            except Exception as exc:
                gaps[name] = {"category": type(exc).__name__, "task": tasks[name], "partial": []}
    return {"findings": results, "coverage_gaps": gaps}

def save_manifest(path, result):
    """Atomic replacement in one filesystem; not a distributed transaction."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(result, indent=2), encoding="utf-8")
    tmp.replace(path)

def synthesize(report):
    # Preserve conflicting values openly; never merge them into an invented average.
    lines = [f"- {f['claim']} [{f['source']}; {f['date']}] Evidence: {f['evidence']}"
             for group in report["findings"].values() for f in group]
    lines += [f"- Coverage gap: {name} ({err['category']})" for name, err in report["coverage_gaps"].items()]
    return "\n".join(lines)
