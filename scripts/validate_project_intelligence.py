#!/usr/bin/env python3
"""Stdlib-only structural and deterministic gate tests, not an LLM behavioral test."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def decide(weights, scores, blockers, essential_uninspected=False):
    if set(weights) != set(scores) or sum(weights.values()) != 100:
        raise ValueError("Invalid dimensions/weights")
    if any(type(w) is not int or w <= 0 for w in weights.values()):
        raise ValueError("Invalid weight")
    if any(type(s) is not int or not 0 <= s <= 5 for s in scores.values()):
        raise ValueError("Invalid score")
    if set(blockers) - {"P0", "P1", "P2", "P3"}:
        raise ValueError("Invalid severity")
    # Numerator of exact score; avoid float classification.
    n = sum(weights[k] * scores[k] for k in weights)
    level = ("READY" if n >= 450 else "CONDITIONAL" if n >= 375
             else "NOT READY" if n >= 250 else "REBUILD")
    if {"P0", "P1"}.intersection(blockers) and level in {"READY", "CONDITIONAL"}:
        level = "NOT READY"
    elif essential_uninspected and level == "READY":
        level = "CONDITIONAL"
    return n / 5, level

def check(condition, message):
    if not condition:
        raise AssertionError(message)

def main():
    index = json.loads((ROOT / "skills/project-intelligence-index.json").read_text())
    check(len(index["skills"]) == 4, "Expected four skills")
    names, ids = set(), set()
    count = 0
    links = 0
    for sk in index["skills"]:
        name, weights = sk["name"], sk["weights"]
        check(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) and len(name) <= 64, name)
        check(name not in names, f"Duplicate skill: {name}")
        names.add(name)
        path = ROOT / sk["path"]
        check(path.parent.name == name and path.name == "SKILL.md", name)
        skill = path.read_text()
        check(len(skill.splitlines()) < 500, f"{name}: too long")
        fm = re.match(r"^---\nname: ([^\n]+)\ndescription: (.+)\n---\n", skill)
        check(fm and fm.group(1) == name, f"{name}: invalid frontmatter")
        check(0 < len(json.loads(fm.group(2))) <= 1024, f"{name}: description length")
        check(f"v{sk['version']}" in skill, f"{name}: version mismatch")
        check("## Criterios de aceptación" in skill and "## Rúbrica" in skill and "P0" in skill and "P1" in skill, f"{name}: incomplete")
        in_doc = dict((k, int(w)) for k,w in re.findall(r"\(`([a-z]+)`\) \| (\d+) \|", skill))
        check(in_doc == weights and sum(weights.values()) == 100, f"{name}: rubric/index mismatch")
        for md in [path, path.parent/"README.md", path.parent/"references/README.md", ROOT/"workflows/project-intelligence.md"]:
            txt = md.read_text()
            for dest in re.findall(r"\]\(([^)]+)\)", txt):
                if dest.startswith(("https://", "http://", "#")):
                    continue
                check((md.parent / dest.split("#")[0]).exists(), f"Broken link {md}: {dest}")
                links += 1
        fixture = json.loads((path.parent/"tests/cases.json").read_text())
        check(fixture["skill"] == name and fixture["version"] == sk["version"], f"{name}: fixture identity mismatch")
        check(len(fixture["cases"]) == 7, f"{name}: expected seven cases")
        for case in fixture["cases"]:
            check(case["synthetic"] is True and case["prompt"] and case["expected_behavior"], case["id"])
            check(case["id"] not in ids, f"Duplicate case {case['id']}")
            ids.add(case["id"])
            f = case["gate_fixture"]
            score, verdict = decide(weights, f["scores"], f["blockers"], f["essential_uninspected"])
            check(verdict == f["expected_verdict"], f"{case['id']}: {score} {verdict} != {f['expected_verdict']}")
            print(f"PASS {case['id']} {score:g}/100 {verdict}")
            count += 1
    # Independent boundary cases and malformed inputs.
    checks = [(90,"READY"),(89,"CONDITIONAL"),(75,"CONDITIONAL"),(74,"NOT READY"),(50,"NOT READY"),(49,"REBUILD")]
    for n, expected in checks:
        _, actual = decide({"a":n,"b":100-n},{"a":5,"b":0},[])
        check(actual == expected, f"Boundary {n}")
    check(decide({"a":100},{"a":5},["P0"],True)[1] == "NOT READY", "P0 precedence")
    check(decide({"a":100},{"a":5},["P1"],True)[1] == "NOT READY", "P1 precedence")
    check(decide({"a":100},{"a":5},[],True)[1] == "CONDITIONAL", "missing material gate")
    check(decide({"a":100},{"a":1},["P0"],True)[1] == "REBUILD", "preserve REBUILD")
    for bad in [({"a":99},{"a":5},[]),({"a":100},{"b":5},[]),({"a":100},{"a":6},[]),({"a":100},{"a":True},[]),({"a":100},{"a":5},["P4"])]:
        try:
            decide(*bad)
        except ValueError:
            continue
        raise AssertionError(f"Accepted malformed fixture {bad}")
    print(f"PASS: {len(names)} skills, {count} gate fixtures, 15 boundary/invalid-input checks, {links} local link checks.")
    print("Scope: static structure and deterministic gates only; behavioral evaluation is separate.")

if __name__ == "__main__":
    main()
