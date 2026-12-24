"""Validate presentation score arithmetic and gates. Python 3 standard library only."""
import json
import math
import sys
from pathlib import Path

WEIGHTS = json.loads((Path(__file__).resolve().parents[1] / "rubrics/weights.json").read_text(encoding="utf-8"))
CHECKS = {"essential_material", "opened_final", "rendered_all", "mandatory_requirements", "applicable_gates_clear"}

def evaluate(data):
    if not isinstance(data, dict) or set(data) != {"scores", "findings", "checks"}:
        raise ValueError("Expected exactly scores, findings, checks")
    scores, findings, checks = data["scores"], data["findings"], data["checks"]
    if not isinstance(scores, dict) or set(scores) != set(WEIGHTS):
        raise ValueError("Exactly eight score keys required")
    for score in scores.values():
        if score is not None and (type(score) not in (int, float) or not 0 <= score <= 5 or not math.isfinite(score)):
            raise ValueError("Scores must be finite 0–5 or null")
    if not isinstance(checks, dict) or set(checks) != CHECKS or any(type(v) is not bool for v in checks.values()):
        raise ValueError("All checks must be explicit booleans")
    if not isinstance(findings, list):
        raise ValueError("Findings must be a list")
    ids, active = set(), set()
    for finding in findings:
        if (not isinstance(finding, dict) or set(finding) != {"id", "severity", "open"}
                or not isinstance(finding["id"], str) or not finding["id"].strip() or finding["id"] in ids
                or finding["severity"] not in ("P0", "P1", "P2", "P3") or type(finding["open"]) is not bool):
            raise ValueError("Invalid or duplicate finding")
        ids.add(finding["id"])
        if finding["open"]:
            active.add(finding["severity"])
    total = None if None in scores.values() else math.fsum(WEIGHTS[k] * v / 5 for k, v in scores.items())
    if "P0" in active:
        status = "BLOCKED"
    elif total is None or not all(checks.values()):
        status = "PROVISIONAL"
    elif total < 80:
        status = "REBUILD"
    elif total < 90 or "P1" in active:
        status = "CONDITIONAL"
    else:
        status = "READY"
    return {"score": total, "status": status,
            "excellent": status == "READY" and total >= 95,
            "unverified_checks": sorted(k for k, v in checks.items() if not v),
            "unscored_dimensions": sorted(k for k, v in scores.items() if v is None)}

def main():
    try:
        if len(sys.argv) != 2:
            raise ValueError("Usage: validate.py evaluation.json")
        data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
        print(json.dumps(evaluate(data), ensure_ascii=False, indent=2))
    except (ValueError, OSError, TypeError) as error:
        print(str(error), file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    sys.exit(main())
