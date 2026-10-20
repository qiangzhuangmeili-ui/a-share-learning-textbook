#!/usr/bin/env python3
"""Create a student-only source bundle, not a release or a public repository.

Use an explicit four-file allowlist, strip editor-only Markdown comments and
teacher-only JSON fields, and verify the archive after writing it. Never
archive the full repository or its Git history.

Usage:
    python scripts/build_student_bundle.py
    python scripts/build_student_bundle.py --check-only

WARNING: A safe student ZIP does NOT remove sensitive teacher answers from
this private source repository or its Git history. Do not flip that repo public.
"""
import argparse
import io
import json
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = ROOT / "dist" / "student-01-A.zip"
SOURCE_FILES = (
    "lessons/unit-01/01-A.md",
    "assessment/unit-01/01-A.md",
    "cards/unit-01/01-A.json",
    "figures/unit-01/01-A-funds.svg",
)
ALLOWED = set(SOURCE_FILES) | {"README-STUDENT.txt", "manifest.json"}
FORBIDDEN_TEXT = (
    "reviews/",
    "instructor-rubric",
    "private-key/",
    "claim_mapping:",
    "C-01-A-",
    "SRC-",
    "G0–G7",
    "教师和学习台使用的题号映射",
    "保密答案索引",
)
STUDENT_CARD_FIELDS = {
    "card_id", "node_id", "aligned_node_ids", "kind", "difficulty",
    "answer_format", "front", "hint", "reveal_hint", "learning_anchor",
}


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def strip_editor_comments(md):
    return re.sub(r"<!--.*?-->", "", md, flags=re.DOTALL).lstrip("\n")


def student_cards(data):
    obj = json.loads(data)
    if obj.get("lesson_id") != "01-A" or len(obj.get("cards", [])) != 7:
        raise ValueError("Unexpected assessment payload")
    cards = []
    for item in obj["cards"]:
        safe = {key: value for key, value in item.items() if key in STUDENT_CARD_FIELDS}
        if "front" not in safe or "node_id" not in safe or "hint" not in safe:
            raise ValueError("Card missing required learner fields")
        if safe.get("reveal_hint") != "after_initial_response":
            raise ValueError("Practice hint must follow an initial response")
        cards.append(safe)
    return json.dumps({
        "lesson_id": "01-A",
        "student_facing": True,
        "cards": cards,
        "hint_display_rule": "after_initial_response",
        "mastery_rule": "assessment_verified_separately"
    }, ensure_ascii=False, indent=2) + "\n"


def check_text(name, value):
    for blocked in FORBIDDEN_TEXT:
        if blocked.casefold() in value.casefold():
            raise ValueError(f"Editor or instructor token appeared in student export: {name}: {blocked}")


def make_bundle():
    bundle = {}
    for name in SOURCE_FILES:
        content = read(name)
        if name.endswith(".md"):
            content = strip_editor_comments(content)
        elif name.endswith(".json"):
            content = student_cards(content)
        check_text(name, content)
        bundle[name] = content.encode("utf-8")

    lesson = bundle[SOURCE_FILES[0]].decode("utf-8")
    if "../../figures/unit-01/01-A-funds.svg" not in lesson:
        raise ValueError("Student chapter does not link the included SVG")

    readme = ("01-A《金融体系为什么存在？》｜学生阅读资料\n"
              "此压缩包仅包含中文教材、学生练习、学生自检卡和原创示意图。\n"
              "建议从 lessons/unit-01/01-A.md 开始阅读；请先独立答题。\n"
              "本文件包不是已完成独立审稿的正式出版物。\n"
              "这里没有教师参考答案，也不会自动判断是否掌握。\n")
    manifest = {
        "lesson_id": "01-A",
        "audience": "student",
        "status": "editorial-preview-not-released",
        "file_count": len(SOURCE_FILES),
        "files": list(SOURCE_FILES),
        "contains_answer_key": False,
        "contains_git_history": False,
    }
    bundle["README-STUDENT.txt"] = readme.encode("utf-8")
    bundle["manifest.json"] = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    return bundle


def archive_bytes(bundle):
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for name in sorted(bundle):
            info = zipfile.ZipInfo(name, date_time=(2020, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, bundle[name])
    data = stream.getvalue()
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        names = z.namelist()
        if set(names) != ALLOWED or len(names) != len(ALLOWED):
            raise AssertionError(f"Unexpected file paths in learner ZIP: {names}")
        for name in names:
            payload = z.read(name).decode("utf-8")
            check_text(name, payload)
        card_obj = json.loads(z.read(SOURCE_FILES[2]))
        if any(set(c) - STUDENT_CARD_FIELDS for c in card_obj["cards"]):
            raise AssertionError("Card export contains non-student fields")
        if any("answer_ref" in c or "common_mistake_tags" in c for c in card_obj["cards"]):
            raise AssertionError("Teacher reference present in card bundle")
    return data


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-only", action="store_true", help="Build and verify in memory; no ZIP written")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Output ZIP path")
    args = parser.parse_args()
    payload = archive_bytes(make_bundle())
    if not args.check_only:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_bytes(payload)
    print(f"OK: student-only ZIP allowlist={len(ALLOWED)} files; {len(payload)} bytes; "
          f"sanitized comments/cards; output={'memory only' if args.check_only else args.out}")
    print("NOTE: source Git history still contains teacher materials; never make source repo public.")


if __name__ == "__main__":
    main()
