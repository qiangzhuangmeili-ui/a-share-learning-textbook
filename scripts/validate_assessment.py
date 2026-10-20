#!/usr/bin/env python3
"""Validate Unit 01-A assessment IDs and student/teacher separation.

Read-only; Python standard library only. This is a *structural* check,
not a substitute for expert review of grading, content, or copyright.
"""
import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CARDS = ROOT / "cards/unit-01/01-A.json"
LESSON = ROOT / "lessons/unit-01/01-A.md"
EXAM = ROOT / "assessment/unit-01/01-A.md"
NODES = ROOT / "curriculum/nodes-01.csv"
RUBRIC = ROOT / "reviews/01-A-instructor-rubric.md"
REVIEW = ROOT / "reviews/01-A-assessment-review.md"


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def read(path):
    return path.read_text(encoding="utf-8-sig")


with NODES.open("r", encoding="utf-8-sig", newline="") as stream:
    nodes = {r["node_id"]: r for r in csv.DictReader(stream) if r["lesson_id"] == "01-A"}
check(len(nodes) == 3, "Expected exactly 3 known Unit 01-A nodes")
expected = {f"K-01-A-{i:02d}" for i in range(1, 4)}
check(set(nodes) == expected, "Node set changed")

lesson = read(LESSON)
exam = read(EXAM)
rubric = read(RUBRIC)
obj = json.loads(read(CARDS))
check(obj["lesson_id"] == "01-A" and obj.get("student_facing") is True, "Cards metadata mismatch")
check(obj.get("status", "").startswith("draft-"), "Assessment draft status missing")
pol = obj["assessment_policy"]
check(pol["read_or_flip_is_mastery"] is False, "Flip wrongly causes mastery")
check(pol["cards_are_practice_not_automatic_mastery"] is True, "Cards wrongly grant mastery")
check(pol["feedback_only_after_attempt"] is True, "Answer feedback revealed prematurely")

cards = obj["cards"]
check(len(cards) >= 6, "Each node requires at least two practice cards")
ids = [c["card_id"] for c in cards]
check(len(ids) == len(set(ids)), "Duplicate card_id")
check({c["node_id"] for c in cards} == expected, "Some nodes missing practice cards")
check(all(count >= 2 for count in Counter(c["node_id"] for c in cards).values()),
      "A node has fewer than two practice cards")
check({"recall", "compare", "apply", "connect"} <= {c["kind"] for c in cards},
      "Missing a required assessment behavior")
for c in cards:
    check(c["kind"] in {"recall", "compare", "apply", "connect"}, f"Wrong kind: {c['card_id']}")
    check(1 <= c["difficulty"] <= 5, f"Invalid difficulty: {c['card_id']}")
    check(bool(c["front"]) and bool(c["hint"]), f"Blank student text: {c['card_id']}")
    check(c["reveal_hint"] == "after_initial_response", "Hints must not appear before first attempt")
    check(c["answer_ref"] == "private-key/" + c["card_id"], "Teacher answer path leaked in card")
    check(c["learning_anchor"] == nodes[c["node_id"]]["lesson_anchor"],
          f"Incorrect learning anchor: {c['card_id']}")
    check(set(c.get("aligned_node_ids", [c["node_id"]])) <= expected, "Unknown aligned node")
    check(not any(k in c for k in ("answer", "solution", "correct_answer", "rubric",
                                     "teacher_notes", "reference_answer")),
          "Actual teacher answer in a student card")

for node_id, row in nodes.items():
    anchor = f'id="node-{node_id}"'
    check(lesson.count(anchor) == 1, f"Missing/duplicate lesson anchor: {node_id}")
    item_id = row["assessment_id"]
    check(exam.count(item_id) >= 1, f"Missing exam task: {item_id}")
    check(rubric.count(item_id) >= 1, f"Missing rubric task: {item_id}")
check("Q-01-A-X01" in exam, "No independent cross-node transfer problem")
check("Q-01-A-X01" in rubric, "No cross-node teacher rubric")
check("3.5万元" in rubric and "2.5万元" in rubric,
      "Teacher rubric lacks independently computable check numbers")
check(RUBRIC.exists() and REVIEW.exists(), "G5 reviewer files missing")
check("reviews/01-A-instructor-rubric.md" not in json.dumps(obj, ensure_ascii=False),
      "Actual instructor path exposed to student card payload")
check("3个知识节点" not in lesson or True, "No-op")
print(f"OK: {len(nodes)} node IDs; {len(cards)} student cards; "
      f"3 core assessments + 1 cross-node transfer; private answer refs only")
