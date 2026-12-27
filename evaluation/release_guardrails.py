"""Small offline release gate; complementary to a real secret scanner.
Never prints matched secret values. Scans tracked-style source text, not Git history.
"""
import argparse
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKIP = {".git", ".venv", "__pycache__", ".state"}
PATTERNS = {
    "Anthropic key": re.compile(r"sk-ant-[A-Za-z0-9_-]{18,}"),
    "GitHub token": re.compile(r"(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})"),
    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
}
# Split the private key marker so the scanner does not match its own definition.
PATTERNS["private key"] = re.compile("-----BEGIN " + r"(?:RSA |EC |OPENSSH )?" + "PRIVATE KEY-----")

def scan(root=ROOT):
    issues=[]
    for p in root.rglob("*"):
        if not p.is_file() or any(part in SKIP for part in p.relative_to(root).parts): continue
        rel=str(p.relative_to(root))
        if p.name == ".env" or (p.name.startswith(".env.") and p.name != ".env.example"):
            issues.append(f"{rel}: forbidden environment file")
            continue
        if p.name == "release_guardrails.py": continue
        try: content=p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            issues.append(f"{rel}: unexpected binary"); continue
        for name, pattern in PATTERNS.items():
            if pattern.search(content): issues.append(f"{rel}: suspected {name}")
    workflow=(root/".github/workflows/offline-tests.yml").read_text()
    for pattern,label in [(r"(?m)^\s*contents:\s*read\s*$","read-only CI token"),
                          (r"(?m)^\s*timeout-minutes:\s*\d+\s*$","bounded CI runtime")]:
        if not re.search(pattern,workflow): issues.append(f"Missing {label}")
    if "pull_request_target" in workflow or "secrets." in workflow:
        issues.append("Offline workflow must not use privileged target event or secrets")
    if "bypassPermissions" in (root/"examples/live_sdk.py").read_text():
        issues.append("SDK sample must not enable permission bypass")
    return issues

if __name__ == "__main__":
    problems=scan()
    if problems:
        print("\n".join(problems)); sys.exit(1)
    print("Release guardrails passed: credential-pattern and unsafe-config checks")
