"""Independent structural alignment and offline behavior checks. No paid APIs."""
import argparse
import json
import re
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

def run(*args):
    p = subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True, timeout=60)
    return {"passed": p.returncode == 0, "output": (p.stdout+p.stderr).strip()}

def evaluate():
    blueprint = json.loads((ROOT/"evaluation/blueprint.json").read_text())
    coverage, weighted = [], 0.0
    for domain in blueprint["domains"]:
        p = ROOT/domain["lesson"]
        content = p.read_text() if p.is_file() else ""
        rows=[]
        for o in domain["objectives"]:
            keys=[a for a in o["artifacts"] if not (ROOT/a).is_file()]
            present = bool(re.search(r"^## "+re.escape(o["id"])+r"(?:\s|—)",content,re.M)) and not keys
            rows.append({"id":o["id"],"covered":present,"missing_artifacts":keys})
        count=sum(row["covered"] for row in rows)
        weighted += domain["weight"]*count/len(rows)
        coverage.append({"domain":domain["number"],"weight":domain["weight"],"covered":count,"total":len(rows),"objectives":rows})
    # Link verification for simple repo-relative Markdown links, excluding anchors.
    missing=[]
    for path in ROOT.rglob("*.md"):
        if ".venv" in path.parts: continue
        for link in re.findall(r"\]\(([^)\s]+)\)",path.read_text()):
            if link.startswith(("http://","https://","#","mailto:")): continue
            target=link.split("#")[0]
            if target and not (path.parent/target).exists():
                missing.append(f"{path.relative_to(ROOT)} -> {target}")
    tests=run("-m","unittest","discover","-s","tests","-v")
    demo=run("-m","examples.demo")
    guardrails=run("evaluation/release_guardrails.py")
    return {"blueprint_version":blueprint["guide_version"],"coverage":coverage,
            "weighted_structural_coverage_percent":round(weighted,2),
            "missing_relative_links":missing,"offline_tests":tests,"offline_demo":demo,"release_guardrails":guardrails,
            "live_sdk_mcp_api_verification":"NOT RUN - requires credentials, optional packages, approved runtime",
            "human_pedagogy_review":"NOT RUN - requires independent learner and technical reviewer",
            "passed_mechanical_checks":weighted==100 and not missing and tests["passed"] and demo["passed"] and guardrails["passed"]}

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--json",action="store_true")
    result=evaluate()
    if parser.parse_args().json:
        print(json.dumps(result,indent=2))
    else:
        for d in result["coverage"]:
            print(f"D{d['domain']}: {d['covered']}/{d['total']} objective mappings (weight {d['weight']}%)")
        print("Weighted structural coverage:",result["weighted_structural_coverage_percent"],"%")
        print("Offline tests:",result["offline_tests"]["passed"])
        print("Offline demo:",result["offline_demo"]["passed"])
        print("Release guardrails:",result["release_guardrails"]["passed"])
        print("Missing relative links:",result["missing_relative_links"])
        print("Live integrations:",result["live_sdk_mcp_api_verification"])
        print("Human review:",result["human_pedagogy_review"])
    sys.exit(0 if result["passed_mechanical_checks"] else 1)
