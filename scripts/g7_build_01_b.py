#!/usr/bin/env python3
"""01-B G7 offline PDF builder + student-export gate.

Run on a checked-out approved candidate:
  python -m pip install "weasyprint>=66,<70"
  python scripts/g7_build_01_b.py
This does not change GitHub release/approval state.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist" / "01-B"
ASSETS = ["index.html", "assessment.html",
          "figures/01-B-contracts.svg", "figures/01-B-financing-routes.svg",
          "cards.json", "graph.json"]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate() -> dict:
    for name in ASSETS:
        if not (DIST / name).is_file():
            raise AssertionError("Missing student artifact: " + name)

    lesson = (DIST / "index.html").read_text(encoding="utf-8")
    exam = (DIST / "assessment.html").read_text(encoding="utf-8")
    cards = json.loads((DIST / "cards.json").read_text(encoding="utf-8"))
    graph = json.loads((DIST / "graph.json").read_text(encoding="utf-8"))

    forbidden = re.compile(r"(?<![A-Za-z0-9])(?:G[0-7]|Q-01-B-(?:X)?[0-9]+)(?![A-Za-z0-9])|private-key|instructor-vault", re.I)
    for name, text in (("index", lesson), ("assessment", exam)):
        if forbidden.search(text):
            raise AssertionError("Student HTML leaked editorial or assessment machine codes: " + name)
        if text.count("<table>") != text.count("</table>"):
            raise AssertionError("Unbalanced tables in " + name)

    anchors = re.findall(r'id="node-K-01-B-0[1-3]"', lesson)
    if len(anchors) != 3 or len(set(anchors)) != 3:
        raise AssertionError("Missing or duplicate lesson anchors")
    for src in ("figures/01-B-contracts.svg", "figures/01-B-financing-routes.svg"):
        if f'src="{src}"' not in lesson:
            raise AssertionError("Broken image link: " + src)
        figure = (DIST / src).read_text(encoding="utf-8")
        if "<title" not in figure or "<desc" not in figure:
            raise AssertionError("SVG missing text alternative: " + src)
    if 'href="assessment.html"' not in lesson or 'href="index.html"' not in exam:
        raise AssertionError("Broken internal course navigation")
    if "资金提供方的主要风险或不确定性" not in exam:
        raise AssertionError("Question 3 risk viewpoint drifted")

    if len(cards["cards"]) != 7:
        raise AssertionError("Incorrect card count")
    if any("answer_ref" in card for card in cards["cards"]):
        raise AssertionError("Private answer pointer leaked to student cards")
    if len(graph["nodes"]) != 21 or len(graph["edges"]) != 35:
        raise AssertionError("Unexpected graph size")
    ids = {n["node_id"] for n in graph["nodes"]}
    if any(e["source_id"] not in ids or e["target_id"] not in ids for e in graph["edges"]):
        raise AssertionError("Broken graph node reference")
    prerequisites = [e for e in graph["edges"] if e["relation"] == "requires"]
    if len(prerequisites) != 29:
        raise AssertionError("Unexpected prerequisite edge count")
    outgoing: dict[str, list[str]] = {}
    for e in prerequisites:
        outgoing.setdefault(e["source_id"], []).append(e["target_id"])
    state: dict[str, int] = {}

    def visit(node: str) -> None:
        if state.get(node) == 1:
            raise AssertionError("Graph prerequisite cycle: " + node)
        if state.get(node) == 2:
            return
        state[node] = 1
        for nxt in outgoing.get(node, []):
            visit(nxt)
        state[node] = 2

    for item in ids:
        visit(item)
    return {name: sha256(DIST / name) for name in ASSETS}


if __name__ == "__main__":
    passed = validate()
    print("G7 student HTML, SVG, card, graph and answer isolation: PASS")
    for name, digest in passed.items():
        print("SHA256", name, digest)
    try:
        from weasyprint import HTML
    except ImportError as err:
        raise SystemExit('Install WeasyPrint: python -m pip install "weasyprint>=66,<70"') from err
    for source, output in [("index.html", "01-B.pdf"),
                           ("assessment.html", "01-B-assessment.pdf")]:
        HTML(filename=str(DIST / source), base_url=str(DIST)).write_pdf(str(DIST / output))
        if (DIST / output).stat().st_size < 2048:
            raise AssertionError("Generated PDF unexpectedly small: " + output)
        print("GENERATED", output, (DIST / output).stat().st_size, sha256(DIST / output))
    print("G7 builder PASS. Publication still needs authorised review, manifest and explicit approval.")
