#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build a local, student-only 01-D G7 engineering candidate.

Usage (from repository root):
    python -m pip install -r scripts/requirements-g7.txt
    python scripts/build_01d_g7.py --out-dir dist/01-D-candidate

The resulting HTML, PDFs and ZIP are review candidates, NOT a release.
No teacher vault, source ledgers, reviews, private keys or student progress
are read or packaged. Source versions must be frozen/reviewed before release.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE_FILES = (
    "lessons/unit-01/01-D.md",
    "assessment/unit-01/01-D.md",
    "assessment/unit-01/01-D-self-check.md",
    "cards/unit-01/01-D.json",
    "lessons/unit-01/figures/01-D-two-axes.svg",
    "curriculum/nodes-01.csv",
    "curriculum/edges-01.csv",
)
CSS = """@page{size:A4;margin:17mm 16mm}
:root{font-family:"Noto Sans CJK SC","Source Han Sans SC","Microsoft YaHei",sans-serif;color:#1b2938}
body{background:#f1f5f7;margin:0;line-height:1.78}
header{background:#163f5d;color:white;padding:18px}
header nav{max-width:920px;margin:auto}
header a{color:white;margin-right:24px}
main{max-width:920px;margin:22px auto;padding:36px 48px;background:white;border:1px solid #dde6ee}
h1,h2,h3{color:#18425d;line-height:1.4;break-after:avoid}
h2{border-top:1px solid #e4ebf0;padding-top:20px;margin-top:40px}
img{max-width:100%;height:auto;display:block;margin:12px auto}
table{border-collapse:collapse;width:100%;font-size:.91em;line-height:1.5}
th,td{border:1px solid #d2dee7;padding:9px;text-align:left;vertical-align:top}
th{background:#edf4f8}
pre,blockquote{background:#f3f6f8;padding:13px}
blockquote{border-left:4px solid #8ab0c9}
a{color:#0d5b86}code{background:#f0f3f7;padding:0 2px}
details{background:#f2f7fa;padding:12px;margin:12px 0;border:1px solid #dae5ed}
.review-status{font-size:12px;padding:4px 10px;border:1px solid #bed1de;display:inline-block}
@media(max-width:700px){main{margin:0;padding:18px}header a{margin-right:12px}}
@media print{
body{background:white;font-size:10.5pt;line-height:1.5}
header,.review-status{display:none}
main{max-width:none;margin:0;padding:0;border:0}
h1,h2,h3,figure,table{break-inside:avoid}
}
"""

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
    def handle_starttag(self, tag, attrs):
        vals = dict(attrs)
        if "id" in vals:
            self.ids.add(vals["id"])
        if tag == "a" and vals.get("href"):
            self.links.append(("href", vals["href"]))
        if tag == "img" and vals.get("src"):
            self.links.append(("src", vals["src"]))

def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def render_markdown(markdown: str, title: str, image_path: str | None = None) -> str:
    import mistune
    render = mistune.create_markdown(escape=False, plugins=["table", "strikethrough"])
    out = render(markdown)
    if image_path:
        out = out.replace('src="figures/01-D-two-axes.svg"', f'src="{image_path}"')
        out = out.replace('href="figures/01-D-two-axes.svg"', f'href="{image_path}"')
    out = out.replace('href="../../lessons/unit-01/01-D.md#', 'href="index.html#')
    nav = '<a href="index.html">教材</a><a href="assessment.html">正式练习</a><a href="self-check.html">自检卡</a>'
    return (f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<meta name="robots" content="noindex,nofollow"><title>{html.escape(title)}</title>'
            f'<style>{CSS}</style></head><body><header><nav>{nav}</nav></header>'
            f'<main><span class="review-status">工程预览候选 · 未发布</span>{out}</main></body></html>')

def validate_inputs() -> tuple[dict, dict]:
    missing = [str(p) for p in SOURCE_FILES if not (ROOT / p).is_file()]
    if missing:
        raise RuntimeError("Missing source files: " + ", ".join(missing))
    lesson_text = (ROOT / "lessons/unit-01/01-D.md").read_text("utf-8")
    assert "两轴资产识别图/表" in lesson_text, "Revised two-axis learning artifact is missing"
    assert "它们不是同一逻辑层级" in lesson_text, "Heterogeneous-label caveat is missing"
    assert "分类树" not in lesson_text, "Outdated single-tree terminology remains in student lesson"
    cards = json.loads((ROOT / "cards/unit-01/01-D.json").read_text("utf-8"))
    arr = cards["cards"]
    assert len(arr) == 9 and len({a["card_id"] for a in arr}) == 9
    assert all(a.get("answer_ref") is None for a in arr), "Student card contains an answer_ref"
    expected = {"Q-01-D-01", "Q-01-D-02", "Q-01-D-03"}
    assert set(cards["assessment_ids"]) == expected
    with (ROOT / "curriculum/nodes-01.csv").open(encoding="utf-8-sig", newline="") as f:
        nodes = list(csv.DictReader(f))
    with (ROOT / "curriculum/edges-01.csv").open(encoding="utf-8-sig", newline="") as f:
        edges = list(csv.DictReader(f))
    ids = {a["node_id"] for a in nodes}
    assert len(nodes) == 21 and len(ids) == 21
    assert all(a["source_id"] in ids and a["target_id"] in ids for a in edges)
    g = {}
    for e in edges:
        if e["relation"] == "requires":
            g.setdefault(e["source_id"], []).append(e["target_id"])
    colors = {}
    def visit(node):
        if colors.get(node) == 1:
            raise RuntimeError("Prerequisite cycle at " + node)
        if colors.get(node) == 2:
            return
        colors[node] = 1
        for other in g.get(node, []):
            visit(other)
        colors[node] = 2
    for node in ids:
        visit(node)
    assert sum(e["relation"] == "requires" for e in edges) == 30
    for n in ("K-01-D-01", "K-01-D-02", "K-01-D-03"):
        row = next(r for r in nodes if r["node_id"] == n)
        assert any(c["node_id"] == n and c["assessment_id"] == row["assessment_id"] for c in arr)
    return cards, {"nodes": len(nodes), "requires_edges": 30, "cards": len(arr), "assessment_ids": sorted(expected)}

def check_html_links(root: Path, pages: tuple[str, ...]) -> dict:
    report = {"checked_local_links": 0, "external_links": 0, "pages": []}
    parsed = {}
    for page in pages:
        data = (root / page).read_text("utf-8")
        parser = Links()
        parser.feed(data)
        parsed[page] = parser
        report["pages"].append({"file": page, "ids": len(parser.ids), "links": len(parser.links)})
    assert {"node-K-01-D-01","node-K-01-D-02","node-K-01-D-03"}.issubset(parsed["index.html"].ids)
    assert {"assessment-Q-01-D-01","assessment-Q-01-D-02","assessment-Q-01-D-03"}.issubset(parsed["assessment.html"].ids)
    for page, parser in parsed.items():
        for kind, raw in parser.links:
            if raw.startswith(("https://","http://","mailto:")):
                report["external_links"] += 1
                continue
            href, _, fragment = raw.partition("#")
            dest = (root / page).parent / href if href else (root / page)
            dest = dest.resolve()
            if not dest.is_relative_to(root.resolve()) or not dest.exists():
                raise RuntimeError(f"Broken local {kind}: {page} -> {raw}")
            report["checked_local_links"] += 1
            if fragment and dest.name in parsed and fragment not in parsed[dest.name].ids:
                raise RuntimeError(f"Broken HTML anchor: {page} -> {raw}")
    return report

def build(outdir: Path) -> None:
    cards, checks = validate_inputs()
    try:
        from weasyprint import HTML
    except ImportError as exc:
        raise RuntimeError("pip install -r scripts/requirements-g7.txt") from exc
    outdir.mkdir(parents=True, exist_ok=True)
    for rel in SOURCE_FILES:
        dest = outdir / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / rel, dest)
    pages = (
        ("index.html", "lessons/unit-01/01-D.md", "01-D 教材", "lessons/unit-01/figures/01-D-two-axes.svg"),
        ("assessment.html", "assessment/unit-01/01-D.md", "01-D 正式练习", None),
        ("self-check.html", "assessment/unit-01/01-D-self-check.md", "01-D 自检卡", None),
    )
    for name, source, title, image in pages:
        body = (ROOT / source).read_text("utf-8")
        (outdir / name).write_text(render_markdown(body, title, image), encoding="utf-8")
    link_check = check_html_links(outdir, tuple(p[0] for p in pages))
    pdf_files = []
    for html_name, pdf_name in (
        ("index.html", "01-D-阅读教材.pdf"),
        ("assessment.html", "01-D-独立练习.pdf"),
        ("self-check.html", "01-D-自检卡.pdf"),
    ):
        HTML(filename=str(outdir / html_name), base_url=str(outdir)).write_pdf(str(outdir / pdf_name))
        pdf_file = outdir / pdf_name
        assert pdf_file.read_bytes().startswith(b"%PDF-"), pdf_name + " was not built"
        pdf_files.append(pdf_name)
    allowed = {str(Path(p)) for p in SOURCE_FILES} | {x[0] for x in pages} | set(pdf_files)
    forbidden = ("rubrics/", "tests/01-D-rubric-regression", "private-key/", "answer_ref\": \"private")
    for rel in allowed:
        p = outdir / rel
        if p.suffix.lower() in (".md",".html",".json",".csv",".svg"):
            contents = p.read_text("utf-8")
            for secret in forbidden:
                assert secret not in contents, f"Forbidden teacher material reference in {rel}"
    manifest = {
        "lesson_id": "01-D",
        "status": "classification-revision-candidate-not-released",
        "candidate_date": "2026-10-25",
        "review": "classification-model revision 2026-10-25; prior G6 95/100 applies only to pre-revision SHA; targeted review pending",
        "input_sha256": {p: sha256(ROOT/p) for p in SOURCE_FILES},
        "build_sha256": {p: sha256(outdir/p) for p in sorted(allowed)},
        "checks": {**checks, **link_check, "pdf_built": len(pdf_files),
                   "teacher_materials_included": False, "published": False},
        "outstanding": ["final external link/status recheck", "copyright/legal effective-date signoff",
                        "release authorization", "device/real-learner tests not represented"],
    }
    (outdir/"manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+"\n",encoding="utf-8")
    with zipfile.ZipFile(outdir/"01-D-student-candidate.zip","w",zipfile.ZIP_DEFLATED) as bundle:
        for path in list(sorted(allowed))+["manifest.json"]:
            bundle.write(outdir/path, arcname=path)
    print(json.dumps({"status":"candidate-created-not-published","output":str(outdir.resolve()),
                      "pdfs":pdf_files,"local_links":link_check["checked_local_links"],
                      "external_links":link_check["external_links"],
                      "cards":len(cards["cards"])},ensure_ascii=False,indent=2))

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir",default="dist/01-D-candidate",help="Local candidate directory")
    args = p.parse_args()
    build((ROOT/args.out_dir).resolve() if not Path(args.out_dir).is_absolute() else Path(args.out_dir))

if __name__ == "__main__":
    main()
