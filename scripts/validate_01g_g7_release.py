#!/usr/bin/env python3
"""Static release-safety checks for the 01-G G7 student-only candidate package."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
from collections import defaultdict
import argparse
import csv
import hashlib
import json
import re
import zipfile

EXPECTED_HTML = ["index.html", "教材.html", "课后练习.html", "self-check.html"]
EXPECTED_ZIP = {
    "index.html", "教材.html", "课后练习.html", "self-check.html", "README.md", "manifest.json",
    "assets/01-G-financing-relations.svg", "assets/01-G-market-roles.svg",
    "data/nodes-01.csv", "data/edges-01.csv", "data/lesson-map-01.csv",
    "pdf/01-G-教材.pdf", "pdf/01-G-课后练习.pdf", "pdf/01-G-自检卡.pdf",
    "pdf/01-G-完整学习材料.pdf", "pdf/pdf-build-manifest.json",
}

def sha256(data):
    return hashlib.sha256(data).hexdigest()

def git_blob_sha(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()

class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.anchors = set()
        self.links = []
        self.images = []
        self.scripts = 0
        self.embeds = []
        self.title_count = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.anchors.add(a["id"])
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag == "img" and a.get("src"):
            self.images.append(a["src"])
        if tag == "script":
            self.scripts += 1
        if tag in {"iframe", "object", "embed"}:
            self.embeds.append(tag)
        if tag == "h1":
            self.title_count += 1

def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True)
    parser.add_argument("--candidate", required=True)
    args = parser.parse_args()
    root = Path(args.root).resolve()
    candidate = Path(args.candidate).resolve()
    failures = []
    checks = {}
    page_data = {}

    def record(name, passed, detail=None):
        checks[name] = {"pass": bool(passed), "detail": detail}
        if not passed:
            failures.append(name)

    # HTML structure, local navigation, anchors and local image paths.
    for name in EXPECTED_HTML:
        path = candidate / name
        if not path.is_file():
            record(f"html_exists:{name}", False)
            continue
        raw = path.read_text(encoding="utf-8")
        parser_obj = PageParser()
        parser_obj.feed(raw)
        page_data[name] = parser_obj
        lower = raw.lower()
        record(f"html5_doctype:{name}", raw.lstrip().lower().startswith("<!doctype html>"))
        record(f"html_lang_zh_cn:{name}", bool(re.search(r"""<html[^>]+lang=[\"']zh-cn[\"']""", lower)))
        record(f"html_viewport:{name}", 'name="viewport"' in lower)
        record(f"html_csp:{name}", "content-security-policy" in lower and "script-src 'none'" in lower)
        record(f"html_no_scripts:{name}", parser_obj.scripts == 0, parser_obj.scripts)
        record(f"html_no_embeds:{name}", not parser_obj.embeds, parser_obj.embeds)
        record(f"html_one_h1:{name}", parser_obj.title_count == 1, parser_obj.title_count)

    for name, parsed in page_data.items():
        broken = []
        for href in parsed.links:
            parts = urlsplit(href)
            if parts.scheme in {"http", "https", "mailto"} or href.startswith("data:"):
                continue
            target_name = unquote(parts.path)
            target = candidate / target_name if target_name else candidate / name
            try:
                target.resolve().relative_to(candidate)
            except ValueError:
                broken.append({"href": href, "reason": "path escapes candidate root"})
                continue
            if not target.is_file():
                broken.append({"href": href, "reason": "target missing"})
                continue
            if parts.fragment and target.suffix.lower() == ".html":
                target_parser = page_data.get(target.name)
                if target_parser is None:
                    target_parser = PageParser()
                    target_parser.feed(target.read_text(encoding="utf-8"))
                if unquote(parts.fragment) not in target_parser.anchors:
                    broken.append({"href": href, "reason": "fragment missing"})
        for src in parsed.images:
            parts = urlsplit(src)
            if parts.scheme or not (candidate / unquote(parts.path)).is_file():
                broken.append({"src": src, "reason": "local image missing or remote"})
        record(f"html_local_links_and_images:{name}", not broken, broken)

    # Stable learning-node and formal-question anchors.
    if "教材.html" in page_data:
        anchors = page_data["教材.html"].anchors
        expected = {"node-K-01-G-01", "node-K-01-G-02", "node-K-01-G-03"}
        record("stable_node_anchors_3_of_3", expected.issubset(anchors), sorted(expected - anchors))
    if "课后练习.html" in page_data:
        anchors = page_data["课后练习.html"].anchors
        expected = {"Q-01-G-01", "Q-01-G-02", "Q-01-G-03"}
        record("question_anchors_3_of_3", expected.issubset(anchors), sorted(expected - anchors))

    # Student card answer isolation.
    cards = json.loads((root / "cards/unit-01/01-G.json").read_text(encoding="utf-8"))
    card_ids = [c["card_id"] for c in cards.get("cards", [])]
    refs_clear = all(c.get("answer_ref") is None and c.get("rubric_ref") is None for c in cards.get("cards", []))
    record("six_student_cards", len(cards.get("cards", [])) == 6, len(cards.get("cards", [])))
    record("student_card_ids_unique", len(card_ids) == len(set(card_ids)), card_ids)
    record("answer_and_rubric_refs_null", refs_clear)

    # Candidate graph snapshot integrity and prerequisite acyclicity.
    nodes = read_csv(candidate / "data/nodes-01.csv")
    edges = read_csv(candidate / "data/edges-01.csv")
    lesson_map = read_csv(candidate / "data/lesson-map-01.csv")
    node_ids = {x["node_id"] for x in nodes}
    graph = defaultdict(list)
    missing = []
    for edge in edges:
        if edge["source_id"] not in node_ids or edge["target_id"] not in node_ids:
            missing.append(edge)
        if edge["relation"] == "requires":
            graph[edge["source_id"]].append(edge["target_id"])
    state = {}
    def visit(v):
        if state.get(v) == 1:
            raise ValueError("cycle at " + v)
        if state.get(v) == 2:
            return
        state[v] = 1
        for nxt in graph[v]:
            visit(nxt)
        state[v] = 2
    cycle = None
    try:
        for node_id in node_ids:
            visit(node_id)
    except ValueError as exc:
        cycle = str(exc)
    record("graph_node_count_21", len(nodes) == 21, len(nodes))
    record("graph_edge_count_35", len(edges) == 35, len(edges))
    record("graph_requires_count_30", sum(e["relation"] == "requires" for e in edges) == 30)
    record("graph_lesson_map_count_21", len(lesson_map) == 21, len(lesson_map))
    record("graph_all_edge_endpoints_exist", not missing, missing[:3])
    record("graph_requires_acyclic", cycle is None, cycle)

    # Candidate manifest must match the exact source and build outputs.
    manifest = json.loads((candidate / "manifest.json").read_text(encoding="utf-8"))
    input_paths = [
        "lessons/unit-01/01-G.md", "assessment/unit-01/01-G.md", "cards/unit-01/01-G.json",
        "lessons/unit-01/assets/01-G-financing-relations.svg", "lessons/unit-01/assets/01-G-market-roles.svg",
        "curriculum/nodes-01.csv", "curriculum/edges-01.csv", "curriculum/lesson-map-01.csv",
        "sources/sources.csv", "sources/claim-ledgers/01-G.csv",
    ]
    input_mismatches = []
    for rel in input_paths:
        actual = git_blob_sha((root / rel).read_bytes())
        if manifest.get("inputs", {}).get(rel) != actual:
            input_mismatches.append(rel)
    record("manifest_inputs_match_source_blobs", not input_mismatches, input_mismatches)
    html_mismatches = []
    for name in EXPECTED_HTML:
        if manifest.get("outputs", {}).get(name) != git_blob_sha((candidate / name).read_bytes()):
            html_mismatches.append(name)
    record("manifest_html_hashes_match", not html_mismatches, html_mismatches)

    pdf_manifest = json.loads((candidate / "pdf/pdf-build-manifest.json").read_text(encoding="utf-8"))
    pdf_mismatches = []
    for item in pdf_manifest.get("outputs", []):
        path = candidate / "pdf" / item["file"]
        if not path.is_file() or sha256(path.read_bytes()) != item["sha256"] or path.stat().st_size != item["bytes"]:
            pdf_mismatches.append(item["file"])
    record("pdf_manifest_hashes_match", not pdf_mismatches, pdf_mismatches)
    record("manifest_pdf_status_built", manifest.get("pdf_status") == "built", manifest.get("pdf_status"))
    record("manifest_private_candidate", manifest.get("release_status") == "candidate-not-released" and manifest.get("repository_visibility") == "Private")
    record("manifest_public_redistribution_blocked", "no public redistribution authorization" in manifest.get("copyright_status", "").lower())

    # Exact ZIP inventory, CRC, and byte-for-byte comparison with candidate files.
    zip_path = candidate / "01-G-网页学习包.zip"
    zip_failures = []
    with zipfile.ZipFile(zip_path) as zf:
        names = set(zf.namelist())
        if names != EXPECTED_ZIP:
            zip_failures.append({"missing": sorted(EXPECTED_ZIP - names), "unexpected": sorted(names - EXPECTED_ZIP)})
        bad = zf.testzip()
        if bad:
            zip_failures.append({"crc_failure": bad})
        for name in names & EXPECTED_ZIP:
            if zf.read(name) != (candidate / Path(name)).read_bytes():
                zip_failures.append({"content_mismatch": name})
    record("zip_exact_16_student_files_crc_and_content", not zip_failures, zip_failures)
    record("zip_excludes_visual_qa_and_teacher_files",
           all("render-check" not in n and not re.search(r"(teacher|rubric|answer.?key|regression)", n, re.I) for n in EXPECTED_ZIP),
           sorted(EXPECTED_ZIP))

    # Source rights remain private-only where license metadata is unresolved.
    sources = read_csv(root / "sources/sources.csv")
    unresolved = sum(1 for s in sources if s.get("license") in {"未确定", "unknown", ""})
    record("copyright_scope_is_private_only", manifest.get("repository_visibility") == "Private" and unresolved > 0,
           {"source_rows": len(sources), "unresolved_license_rows": unresolved})

    result = {
        "validator": "scripts/validate_01g_g7_release.py",
        "root": str(root),
        "candidate": str(candidate),
        "status": "pass" if not failures else "fail",
        "failures": failures,
        "checks": checks,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if failures:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
