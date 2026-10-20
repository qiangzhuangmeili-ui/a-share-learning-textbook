#!/usr/bin/env python3
"""Check 01-A mastery-gate logic against synthetic reviewer-marked boundary cases.

DO NOT score natural-language answers here. Human assessors separately supply
criterion marks, evidence/coverage flags and critical-error flags.
"""
import json
from math import isclose
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "reviews/01-A-mastery-regression.json"
RUBRIC = ROOT / "reviews/01-A-instructor-rubric.md"
NODES = ROOT / "curriculum/nodes-01.csv"


def require(ok, msg):
    if not ok:
        raise AssertionError(msg)


data = json.loads(FIXTURES.read_text(encoding="utf-8"))
rubric = RUBRIC.read_text(encoding="utf-8")
require(data["lesson_id"] == "01-A" and data["status"] == "synthetic-review-only",
        "Fixture metadata must indicate synthetic reviewer-only cases")
weights = data["criteria_weights"]
require(set(weights) == {"Q-01-A-01", "Q-01-A-02", "Q-01-A-03"},
        "Three independent node exams must have criteria")
require(isclose(data["score_threshold"], 3), "Unexpected pilot passing score")
for item, criteria in weights.items():
    require(isclose(sum(criteria.values()), 4), f"Scoring weights do not total 4: {item}")
    for criterion, max_points in criteria.items():
        require(criterion in rubric, f"Unexplained skill in teacher rubric: {criterion}")
        require(max_points in (0.5, 1), f"Unrecognized criterion max: {criterion}")

ids = set()
positive = negative = 0
for c in data["cases"]:
    ident = c["id"]
    require(ident not in ids, f"Duplicate synthetic case: {ident}")
    ids.add(ident)
    item = c["item_id"]
    require(item in weights, f"Unknown exam: {item}")
    criteria = weights[item]
    points = c["points"]
    observed = c["observed"]
    require(set(points) == set(criteria), f"Missing criterion point keys: {ident}")
    require(set(observed) == set(criteria), f"Missing observed skill keys: {ident}")
    require(all(type(flag) is bool for flag in observed.values()),
            f"Nonboolean evidence flag: {ident}")
    require(isinstance(c["critical_errors"], list), f"Invalid critical-errors format: {ident}")

    for key, n in points.items():
        require(type(n) in (int, float), f"Invalid point value: {ident}/{key}")
        require(n >= 0 and n <= criteria[key], f"Point exceeds max: {ident}/{key}")
        require(isclose(n * 2, round(n * 2)), f"Marks not in half-point increments: {ident}/{key}")
        require(observed[key] is False or n > 0,
                f"Skill marked observed with no mark awarded: {ident}/{key}")

    score = sum(points.values())
    require(isclose(score, c["expected_score"]),
            f"Unexpected fixture score: {ident}")
    passed = score >= data["score_threshold"] and all(observed.values()) and not c["critical_errors"]
    require(passed is c["expected_pass"],
            f"Mastery gate mismatch: {ident}; got {passed}, expected {c['expected_pass']}")
    if passed:
        positive += 1
    else:
        negative += 1

require(positive >= 3 and negative >= 8, "Insufficient positive or adversarial cases")
require(any(c["expected_score"] >= 3 and not c["expected_pass"] and
            not c["critical_errors"] for c in data["cases"]),
        "No boundary test showing score-only pass is unsafe")
print(f"OK: {len(ids)} synthetic human-scored cases; "
      f"{positive} mastery / {negative} non-mastery; "
      "score + required skills + critical-error gates")
