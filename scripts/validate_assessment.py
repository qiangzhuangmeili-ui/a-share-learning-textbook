#!/usr/bin/env python3
"""Validate Unit 01-A student assessments without loading any teacher answers.

Pure structure and policy check; cannot grade student natural-language work.
"""
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CARDS = ROOT / "cards/unit-01/01-A.json"
LESSON = ROOT / "lessons/unit-01/01-A.md"
EXAM = ROOT / "assessment/unit-01/01-A.md"
NODES = ROOT / "curriculum/nodes-01.csv"
CONTRACT = ROOT / "reviews/01-A-grading-contract.json"
REVIEW = ROOT / "reviews/01-A-assessment-review.md"
TEACHER_ANSWER = ROOT / "reviews/01-A-instructor-rubric.md"


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def read(path):
    return path.read_text(encoding="utf-8-sig")


with NODES.open("r", encoding="utf-8-sig", newline="") as stream:
    nodes = {r["node_id"]: r for r in csv.DictReader(stream) if r["lesson_id"] == "01-A"}
expected = {f"K-01-A-{i:02d}" for i in range(1, 4)}
check(set(nodes) == expected, "Expected exactly three Unit 01-A nodes")
lesson, exam = read(LESSON), read(EXAM)
obj = json.loads(read(CARDS))
contract = json.loads(read(CONTRACT))
check(not TEACHER_ANSWER.exists(), "Teacher answer returned to working tree; store in restricted vault")
check(REVIEW.exists(), "G5 review file missing")
check(obj["lesson_id"] == "01-A" and obj.get("student_facing") is True, "Card metadata mismatch")
check(obj.get("status", "").startswith("draft-"), "Assessment status missing")
pol = obj["assessment_policy"]
check(pol["read_or_flip_is_mastery"] is False, "Flipping wrongly causes mastery")
check(pol["cards_are_practice_not_automatic_mastery"] is True, "Cards must not grant mastery")
check(pol["feedback_only_after_attempt"] is True, "Feedback must follow attempt")
check(contract["lesson_id"] == "01-A", "Grading contract lesson mismatch")
check(contract["semantic_grading"] == "human_assessor_only", "Semantic autograder unapproved")
check(contract["mandatory_skill_policy"] == "all required skills must be independently evidenced",
      "Mandatory skill gate absent")
check(contract["critical_error_policy"] == "no critical misconceptions", "Critical-error gate absent")

cards = obj["cards"]
check(len(cards) == 7, "Expected seven cards")
ids = [c["card_id"] for c in cards]
check(len(ids) == len(set(ids)), "Duplicate card_id")
check({c["node_id"] for c in cards} == expected, "Cards omit a node")
check(all(n >= 2 for n in Counter(c["node_id"] for c in cards).values()),
      "Each node requires at least two cards")
check({"recall", "compare", "apply", "connect"} <= {c["kind"] for c in cards},
      "Missing a required study behavior")
for c in cards:
    check(c["kind"] in {"recall", "compare", "apply", "connect"}, "Unrecognized kind")
    check(1 <= c["difficulty"] <= 5, "Invalid difficulty")
    check(bool(c["front"]) and bool(c["hint"]), "Blank student card text")
    check(c["reveal_hint"] == "after_initial_response", "Practice hint prematurely visible")
    check(c["answer_ref"] == "private-key/" + c["card_id"], "Internal reference invalid")
    check(c["learning_anchor"] == nodes[c["node_id"]]["lesson_anchor"], "Bad learning anchor")
    check(set(c.get("aligned_node_ids", [c["node_id"]])) <= expected, "Unknown node reference")
    check(not any(k in c for k in ("answer", "solution", "correct_answer", "rubric",
                                    "teacher_notes", "reference_answer")),
          "Actual answer content appears in student card")

for node_id, node in nodes.items():
    check(lesson.count(f'id="node-{node_id}"') == 1, "Missing/duplicate lesson anchor")
    item = node["assessment_id"]
    check(item in exam, f"Required exam item missing: {item}")
    check(item in contract["items"], f"Missing contract item: {item}")
    check(contract["items"][item]["node_id"] == node_id, f"Wrong exam→node map: {item}")
check("Q-01-A-X01" in exam, "Cross-node exercise missing")
check("reviews/01-A-instructor-rubric.md" not in json.dumps(obj, ensure_ascii=False),
      "Teacher path leaked to student card JSON")
print(f"OK: {len(nodes)} aligned nodes; {len(cards)} student cards; "
      "teacher answer absent from working tree; criterion policy only")
