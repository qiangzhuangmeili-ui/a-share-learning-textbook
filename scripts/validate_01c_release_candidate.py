#!/usr/bin/env python3
"""Reproducible, standard-library 01-C pre-release checks on a PRIVATE checkout.

No teacher keys should ever be copied to the student release package.
To render candidate PDFs on a controlled workstation:
    python scripts/validate_01c_release_candidate.py --pdf-out /safe/private/candidates
Requires optional WeasyPrint; emitted PDFs are NOT release-approved.
"""
import argparse
import csv
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "finished-lessons/01-C/"
INDEX = ROOT / PREFIX / "index.html"
ASSESS = ROOT / PREFIX / "assessment.html"
MANIFEST = ROOT / PREFIX / "manifest.json"
LESSON = ROOT / "lessons/unit-01/01-C.md"
QUESTIONS = ROOT / "assessment/unit-01/01-C.md"
CARDS = ROOT / "cards/unit-01/01-C.json"
NODES = ROOT / "curriculum/nodes-01.csv"
EDGES = ROOT / "curriculum/edges-01.csv"
OUTPUTS = {"index.html": INDEX, "assessment.html": ASSESS}
SVG_TAGS = {"svg", "title", "desc"}
BANNED_TAGS = {"script", "iframe", "object", "embed", "foreignobject", "form"}
REQUIRED_NODE_IDS = [f"node-K-01-C-{i:02}" for i in (1,2,3)]
REQUIRED_Q_IDS = [f"Q-01-C-{i:02}" for i in (1,2,3)]

def git_blob_sha(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + bytes((0,)) + data).hexdigest()

class Scan(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.hrefs, self.svg_count, self.svg_desc, self.svg_title = [], [], 0, 0, 0
        self.errors = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in BANNED_TAGS:
            self.errors.append("disallowed HTML tag: " + tag)
        if a.get("id") is not None:
            self.ids.append(a["id"])
        if tag == "a" and "href" in a:
            self.hrefs.append(a["href"])
        if tag == "svg":
            self.svg_count += 1
        if tag == "title":
            self.svg_title += 1
        if tag == "desc":
            self.svg_desc += 1
        for k in a:
            if k.lower().startswith("on"):
                self.errors.append("inline event handler: " + k)

def read_csv(p):
    with p.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def check_graph(errors):
    nodes, edges = read_csv(NODES), read_csv(EDGES)
    ids = {n["node_id"] for n in nodes}
    if len(ids) != len(nodes) or len(nodes) != 21:
        errors.append("unexpected number or duplicate graph nodes")
    pending, adj = {n: 0 for n in ids}, {n: [] for n in ids}
    for edge in edges:
        s, t = edge["source_id"], edge["target_id"]
        if s not in ids or t not in ids:
            errors.append("dangling graph edge"); continue
        if edge["relation"] == "requires":
            pending[t] += 1
            adj[s].append(t)
    queue = [n for n,d in pending.items() if d == 0]
    i = 0
    while i < len(queue):
        for t in adj[queue[i]]:
            pending[t] -= 1
            if pending[t] == 0:
                queue.append(t)
        i += 1
    if len(queue) != len(nodes):
        errors.append("requires graph cycle")
    return {"nodes":len(nodes), "edges":len(edges), "requires":sum(e["relation"] == "requires" for e in edges), "acyclic":len(queue)==len(nodes)}

def validate():
    errors, parsed, blob_info = [], {}, {}
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    for key, path in OUTPUTS.items():
        data = path.read_bytes()
        html = data.decode("utf-8")
        parser = Scan(); parser.feed(html)
        parsed[key] = parser
        blob_info[PREFIX + key] = git_blob_sha(data)
        errors += [key + ": " + e for e in parser.errors]
        if len(parser.ids) != len(set(parser.ids)):
            errors.append(key + ": repeated document ID")
        if "<!doctype html>" not in html.lower():
            errors.append(key + ": missing doctype")
        if any(s in html.lower() for s in ("rubrics/01-c", "teacher_key", "expected_score", "expected_points")):
            errors.append(key + ": possible teacher-only material")
        for href in parser.hrefs:
            if href.startswith(("http://","https://","mailto:")):
                continue
            name, _, anchor = href.partition("#")
            name = name or key
            if name not in OUTPUTS:
                errors.append(key + ": unlisted relative href " + href)
            elif anchor and anchor not in parsed.get(name, Scan()).ids:
                # Forward cross-page hrefs are checked again below.
                pass
    for key, parser in parsed.items():
        for href in parser.hrefs:
            if href.startswith(("http://","https://","mailto:")):
                continue
            name, _, anchor = href.partition("#")
            name = name or key
            if name in parsed and anchor and anchor not in parsed[name].ids:
                errors.append(key + ": broken hyperlink " + href)
    if parsed["index.html"].svg_count != 3:
        errors.append("expected three inlined original SVG diagrams")
    if parsed["index.html"].svg_desc < 3 or parsed["index.html"].svg_title < 3:
        errors.append("missing SVG descriptions")
    for anchor in REQUIRED_NODE_IDS:
        if parsed["index.html"].ids.count(anchor) != 1:
            errors.append("invalid chapter anchor " + anchor)
    for anchor in REQUIRED_Q_IDS:
        if parsed["assessment.html"].ids.count(anchor) != 1:
            errors.append("invalid assessment anchor " + anchor)
    cards = json.loads(CARDS.read_text(encoding="utf-8"))
    if len(cards.get("cards", [])) != 6:
        errors.append("expected six student cards")
    if cards.get("teacher_key_location") is not None:
        errors.append("student card contains teacher location")
    for card in cards.get("cards", []):
        if card.get("answer_ref") is not None or card.get("rubric_ref") is not None or card.get("mastery_auto_award") is not False:
            errors.append("student card contains teacher answer or auto-mastery")
    for entry in manifest["outputs"]:
        if entry.get("git_blob_sha1"):
            if blob_info.get(entry["path"]) != entry["git_blob_sha1"]:
                errors.append("manifest HTML hash mismatch " + entry["path"])
    for entry in manifest["source_files"]:
        data = (ROOT / entry["path"]).read_bytes()
        if git_blob_sha(data) != entry["git_blob_sha1"]:
            errors.append("manifest source blob hash mismatch " + entry["path"])
    graph_result = check_graph(errors)
    return {"status":"PASS" if not errors else "FAIL", "errors":errors,
            "graph":graph_result, "html_blob_sha1":blob_info,
            "html_files":list(OUTPUTS), "pdf_rendered":False,
            "warning":"This is NOT a complete Git history, copyright, law, visual or final release audit."}

def optional_pdf(output_dir):
    """Two draft files, not a formally reviewed combined release PDF."""
    from weasyprint import HTML
    output_dir.mkdir(parents=True, exist_ok=True)
    files = []
    for name, source in OUTPUTS.items():
        target = output_dir / ("01-C-" + ("教材" if name=="index.html" else "练习") + "-G7候选.pdf")
        HTML(filename=str(source), base_url=str(source.parent)).write_pdf(str(target))
        files.append({"path":str(target), "sha256":hashlib.sha256(target.read_bytes()).hexdigest(),
                      "bytes":target.stat().st_size, "visual_review":"PENDING"})
    return files

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--pdf-out", type=Path, default=None)
    ns = p.parse_args()
    report = validate()
    if ns.pdf_out and report["status"] == "PASS":
        try: report["pdf_candidates"] = optional_pdf(ns.pdf_out)
        except ImportError: report["errors"].append("WeasyPrint not installed")
        except Exception as e: report["errors"].append("PDF render failure: " + str(e))
    if report["errors"]:
        report["status"] = "FAIL"
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if report["status"] != "PASS":
        sys.exit(1)

if __name__ == "__main__":
    main()
