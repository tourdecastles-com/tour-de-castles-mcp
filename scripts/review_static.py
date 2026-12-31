#!/usr/bin/env python3
"""Fail-closed review of pinned static evaluator results. Raw artifacts stay intact."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REVIEW = ROOT / "evals/static-review.json"

def digest(data):
    return hashlib.sha256(data).hexdigest()

def fingerprint(finding, root):
    path = Path(finding["file_path"])
    if path.is_absolute():
        path = path.relative_to(root)
    rel = path.as_posix()
    identity = [rel, finding["severity"], finding["check_name"],
                finding["line_number"], finding["message"]]
    return {
        "path": rel,
        "fingerprint": digest(json.dumps(identity, ensure_ascii=False, separators=(",", ":")).encode()),
        "source_sha256": digest((root / path).read_bytes()) if (root / path).is_file() else None,
    }

def read_report(directory):
    paths = list(directory.glob("skillevaluator-output-*.json"))
    if len(paths) != 1:
        raise ValueError(f"Expected exactly one report in {directory}")
    return json.loads(paths[0].read_text())

def review(out, root, approvals):
    statuses = json.loads((out / "exit-codes.json").read_text())
    expected = {"quality", "harness_skill", "harness_plugin", "tier1_skill", "tier1_plugin", "dataset"}
    if set(statuses) != expected or any(v != 0 for k, v in statuses.items() if k != "tier1_plugin"):
        raise ValueError(f"Static prerequisite failed: {statuses}")
    skill = read_report(out / "tier1-skill")
    full = read_report(out / "tier1-plugin")
    for report in (skill, full):
        if report["version"] != approvals["evaluator"] or report["incomplete_scans"]:
            raise ValueError("Unexpected evaluator version or incomplete scan")
        if any(r["incomplete_scans"] or r.get("tier1_unscanned_paths") for r in report["results"]):
            raise ValueError("Required coverage incomplete")
    if not skill["overall_passed"]:
        raise ValueError("Standalone Skill did not pass")
    if statuses["tier1_plugin"] == 0:
        if not full["overall_passed"]:
            raise ValueError("Inconsistent plugin report")
        return {"status": "pass", "raw_plugin": "pass", "reviewed_findings": 0}
    if statuses["tier1_plugin"] != 1 or full["overall_passed"] or full["total_errors"] != 2 or full["severity_counts"].get("critical") != 0 or full["severity_counts"].get("high") != 2:
        raise ValueError("Unexpected plugin scanner failure")
    failed = [r for r in full["results"] if not r["passed"] and not r["skipped"]]
    if Counter(r["validator"] for r in failed) != Counter(approvals["failed_validators"]):
        raise ValueError("Unreviewed failed validator")
    actual = []
    for r in failed:
        if r["validator"] == "Security Scan" and r.get("skillspector_version") != approvals["scanner"]:
            raise ValueError("Unexpected scanner version")
        for f in r["findings"]:
            actual.append(fingerprint(f, root))
    expected_findings = [{k: row[k] for k in ("path", "fingerprint", "source_sha256")} for row in approvals["findings"]]
    make_key = lambda row: json.dumps(row, sort_keys=True)
    if Counter(map(make_key, actual)) != Counter(map(make_key, expected_findings)):
        raise ValueError("Findings or reviewed source bytes changed; fresh review required")
    # No serious finding in any other validator may be accepted here.
    if any(f["severity"] in {"critical", "high"} for r in full["results"] if r not in failed for f in r["findings"]):
        raise ValueError("Unreviewed serious finding")
    return {"status": "pass_with_reviewed_findings", "raw_plugin": "fail",
            "reviewed_findings": len(actual), "review_sha256": digest(REVIEW.read_bytes())}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    try:
        result = review(args.out, ROOT, json.loads(REVIEW.read_text()))
    except (ValueError, KeyError, OSError, TypeError) as error:
        result = {"status": "fail", "reason": str(error)}
    (args.out / "reviewed-release-gate.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    return int(result["status"] == "fail")

if __name__ == "__main__":
    raise SystemExit(main())
