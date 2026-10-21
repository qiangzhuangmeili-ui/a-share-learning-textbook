#!/usr/bin/env python3
"""Validate 01-B student exercises, answer separation and synthetic mastery gates.

Structural checks only. They cannot judge real students' free-text answers.
"""
import csv
import json
import math
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LESSON = ROOT / "lessons/unit-01/01-B.md"
CARDS = ROOT / "cards/unit-01/01-B.json"
EXAM = ROOT / "assessment/unit-01/01-B.md"
NODES = ROOT / "curriculum/nodes-01.csv"
CONTRACT = ROOT / "reviews/01-B-grading-contract.json"
FIXTURES = ROOT / "reviews/01-B-mastery-regression.json"
REVIEW = ROOT / "reviews/01-B-assessment-review.md"


def require(ok, msg):
    if not ok:
        raise AssertionError(msg)


def text(path):
    return path.read_text(encoding="utf-8-sig")


def data(path):
    return json.loads(text(path))


with NODES.open(encoding="utf-8-sig", newline="") as stream:
    nodes = {row["node_id"]: row for row in csv.DictReader(stream)
             if row["lesson_id"] == "01-B"}
wanted = {f"K-01-B-{i:02d}" for i in range(1, 4)}
require(set(nodes) == wanted, "B curriculum nodes must be stable")
require(not (ROOT / "reviews/01-B-instructor-rubric.md").exists(),
        "Teacher answers must be stored in the independent private instructor vault")
require(not (ROOT / "rubrics/01-B.md").exists(),
        "Do not duplicate restricted answer key into compiling repository")
require(REVIEW.exists(), "G5 editorial review record missing")
lesson, exam, cards_data = text(LESSON), text(EXAM), data(CARDS)
contract, fixtures = data(CONTRACT), data(FIXTURES)

# Student Markdown may retain hidden machine metadata for curriculum linking,
# but G-stage codes and Q IDs must not appear in actual reader-facing text.
def rendered_reader_text(markdown):
    without_comments = re.sub(r"<!--.*?-->", "", markdown, flags=re.S)
    return re.sub(r"<[^>]+>", "", without_comments)


for material, label in ((lesson, "lesson"), (exam, "assessment")):
    visible = rendered_reader_text(material)
    require(re.search(r"(?<![A-Za-z0-9])(?:G[0-7]|Q-01-B-(?:X)?[0-9]+)(?![A-Za-z0-9])",
                      visible) is None,
            "Internal editor or exam IDs leaked to student-visible " + label)
require("<!-- assessment_id: Q-01-B-01;" in exam and
        "<!-- assessment_id: Q-01-B-02;" in exam and
        "<!-- assessment_id: Q-01-B-03;" in exam and
        "<!-- assessment_id: Q-01-B-X01;" in exam,
        "Missing hidden assessment-to-node map for four student exercises")
require("无需花时间手绘表格" in exam,
        "Q3 has not been preformatted to reduce drawing overhead")

require(cards_data["lesson_id"] == "01-B" and cards_data["student_facing"] is True,
        "Student card metadata invalid")
require(cards_data["status"].startswith("draft-"), "Unapproved card status required")
require(cards_data["based_on_lesson_version"] == "0.2", "Lesson/cards version mismatch")
policy = cards_data["assessment_policy"]
for key in ("read_or_flip_is_mastery", "cards_are_practice_not_automatic_mastery"):
    require(policy[key] is False, key + " must be false")
require(policy["feedback_only_after_attempt"] is True, "Feedback is early")
require(policy["prompts_do_not_contain_answers"] is True, "Answers not forbidden")
require(policy["semantic_grading"] == "human_assessor_only", "Automated semantic scoring not approved")
require(policy["independent_exam"] == "assessment/unit-01/01-B.md", "Exam link broken")
require(policy.get("single_final_exam_within_lesson_60min") is True,
        "01-B must have exactly one formal final exam block")
require(policy.get("estimated_exam_minutes") == 10 and
        policy.get("timing_status") == "provisional-awaiting-real-beginner-trial",
        "Exam duration must remain a provisional estimate")
require(policy.get("issuance_sales_terminology") == "elective-not-tested",
        "Specialized issuance sales terms must remain elective")
require("2分钟＋3分钟＋5分钟" in exam, "Exam timing not synchronized")
require("不再另做一套课末10分钟考试" in exam,
        "Double exam loop must be removed")

require(contract["lesson_id"] == fixtures["lesson_id"] == "01-B", "Wrong lesson for grading data")
require(contract["semantic_grading"] == "human_assessor_only", "Natural-language auto-grading forbidden")
require(contract["mandatory_skill_policy"] == "all required skills must be independently evidenced",
        "Required competency gate missing")
require(contract["critical_error_policy"] == "no critical misconceptions",
        "Critical-error gate missing")
require(contract["student_payload_contains_reference_answers"] is False,
        "No reference answer content permitted in student bundle")
require(contract["publish_student_bundle"] is False, "Premature publication flag")
require(math.isclose(contract["threshold"], 3) and math.isclose(contract["score_maximum"], 4),
        "Threshold or maximum changed without calibration")
items = contract["items"]
expected_exam = {f"Q-01-B-{i:02d}" for i in range(1, 4)}
require(set(items) == expected_exam, "Three node exam items required")
require(contract["items"]["Q-01-B-02"]["required_skills"] == [
    "B2_LOAN_INDIRECT", "B2_SECURITY_DIRECT",
    "B2_BROKER_SERVICE", "B2_CLASSIFY_BY_RIGHTS"
], "V0.2 rights-based criterion alignment missing")
require(contract.get("issuance_sales_terminology") == "elective, not a mandatory scoring skill",
        "G5 still incorrectly tests issuance sales classifications")
require("B2_ISSUANCE_DISTINCT" not in str(contract) + str(fixtures),
        "Legacy specialized issuance exam skill leaked into v0.2")
require(fixtures["status"] == "synthetic-review-only",
        "Synthetic fixtures must not resemble actual learner progress")
require(fixtures["criteria_weights"] == {key: value["criterion_weights"]
                                       for key, value in items.items()},
        "Contract weights differ from synthetic fixture weights")

cards = cards_data["cards"]
require(len(cards) == 7, "Expected seven student cards")
require(len({c["card_id"] for c in cards}) == 7, "Duplicate card ids")
require({c["node_id"] for c in cards} == wanted, "Card coverage of nodes incomplete")
require(all(cnt >= 2 for cnt in Counter(c["node_id"] for c in cards).values()),
        "Each node needs at least two student cards")
require({"recall", "compare", "apply", "connect"} <= {c["kind"] for c in cards},
        "Missing recall, compare, apply, or connect")
for c in cards:
    require(c["kind"] in {"recall", "compare", "apply", "connect"}, "Card kind unknown")
    require(1 <= c["difficulty"] <= 5, "Difficulty out of range")
    require(bool(c["front"].strip()) and bool(c["hint"].strip()), "Blank text on student card")
    require(c["reveal_hint"] == "after_initial_response", "Hint prematurely revealed")
    require(c["learning_anchor"] == nodes[c["node_id"]]["lesson_anchor"],
            "Card learning anchor mismatch")
    require(c["answer_ref"] == "private-key/" + c["card_id"],
            "Teacher answer pointer must be opaque")
    require(set(c.get("aligned_node_ids", [c["node_id"]])) <= wanted,
            "Card points outside lesson nodes")
    require(bool(c["common_mistake_tags"]), "Card should identify a diagnostic error class")
    require(not any(key in c for key in
                    ("answer", "solution", "correct_answer", "rubric", "teacher_notes",
                     "reference_answer", "grading_points", "expected_answer")),
            "Student cards contain answer payload keys")

for node in nodes.values():
    require(lesson.count(f'id="node-{node["node_id"]}"') == 1,
            "Node anchor absent or duplicated in textbook")
    exam_id = node["assessment_id"]
    require(exam_id in exam, "Matching independent exam section missing")
    require(exam_id in items and items[exam_id]["node_id"] == node["node_id"],
            "Exam item and node mapping mismatch")
require("Q-01-B-X01" in exam, "Cross-node optional exercise absent")
require("正式" not in exam[:80] or "参考答案" not in exam[:80], "Suspicious exam top matter")
require(not any(x in json.dumps(cards_data, ensure_ascii=False) + exam for x in
                ("rubrics/01-B.md", "reviews/01-B-instructor-rubric.md", "## 参考答案")),
        "Student payload contains private answer file path/section")

for exam_id, item in items.items():
    weights = item["criterion_weights"]
    require(all(type(weight) in (int, float) and weight in (0.5, 1)
                for weight in weights.values()), "Unsupported criterion weight")
    require(math.isclose(sum(weights.values()), 4), "Item total not four points")
    require(set(weights) == set(item["required_skills"]), "Missing mandatory skills")
    require(bool(item["critical_error_tags"]), "Item lacks critical error tags")

seen = set()
pass_count = fail_count = 0
saw_missing_skill_high_score = False
saw_critical_high_score = False
for case in fixtures["cases"]:
    case_id = case["id"]
    require(case_id not in seen, "Duplicate fixture id")
    seen.add(case_id)
    exam_id = case["item_id"]
    require(exam_id in items, "Unknown exam in fixture")
    weights = items[exam_id]["criterion_weights"]
    points = case["points"]
    observed = case["observed"]
    require(set(points) == set(weights) == set(observed), "Fixture lacks criterion data")
    require(isinstance(case["critical_errors"], list), "Critical error list missing")
    require(all(type(v) is bool for v in observed.values()), "Observed must be boolean")
    for skill_id, score in points.items():
        require(type(score) in (int, float) and 0 <= score <= weights[skill_id] and
                math.isclose(score * 2, round(score * 2)),
                "Criterion score invalid")
        require(not observed[skill_id] or score > 0,
                "Observed skill with no credited performance")
    score = sum(points.values())
    require(math.isclose(score, case["expected_score"]), "Fixture score wrong")
    passed = (score >= contract["threshold"] and all(observed.values()) and
              not case["critical_errors"])
    require(passed is case["expected_pass"], "Mastery gate regression mismatch: " + case_id)
    if passed:
        pass_count += 1
    else:
        fail_count += 1
    saw_missing_skill_high_score |= score >= 3 and not all(observed.values()) and not passed
    saw_critical_high_score |= score >= 3 and bool(case["critical_errors"]) and not passed

require(pass_count >= 3 and fail_count >= 8, "Insufficient adversarial fixtures")
require(saw_missing_skill_high_score and saw_critical_high_score,
        "Need score-only false positives both for missing skills and critical errors")
print(f"OK: 01-B {len(nodes)} node links, {len(cards)} practice cards; "
      f"{len(seen)} synthetic scoring cases ({pass_count} pass, {fail_count} fail); "
      "restricted teacher answers absent. No natural-language grading performed.")
