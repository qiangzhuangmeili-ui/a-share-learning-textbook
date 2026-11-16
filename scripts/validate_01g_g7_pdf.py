#!/usr/bin/env python3
"""Validate 01-G G7 student PDF outputs and optionally render visual samples."""
from pathlib import Path
import argparse
import hashlib
import json
import re

import pymupdf
from pypdf import PdfReader

EXPECTED = [
    "01-G-教材.pdf",
    "01-G-课后练习.pdf",
    "01-G-自检卡.pdf",
    "01-G-完整学习材料.pdf",
]
SAMPLES = {
    "01-G-教材.pdf": [0, 4, 8, 9],
    "01-G-课后练习.pdf": [0, 2, 4],
    "01-G-自检卡.pdf": [0, 1],
    "01-G-完整学习材料.pdf": [0, 9, 10, 17],
}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pdf-dir", required=True)
    parser.add_argument("--render-dir")
    args = parser.parse_args()
    pdf_dir = Path(args.pdf_dir)
    manifest = json.loads((pdf_dir / "pdf-build-manifest.json").read_text(encoding="utf-8"))
    declared = {x["file"]: x for x in manifest["outputs"]}
    results = []
    failures = []

    if set(declared) != set(EXPECTED):
        failures.append("PDF manifest does not declare exactly the four expected outputs.")

    render_dir = Path(args.render_dir) if args.render_dir else None
    if render_dir:
        render_dir.mkdir(parents=True, exist_ok=True)

    for name in EXPECTED:
        path = pdf_dir / name
        if not path.is_file():
            failures.append(f"Missing PDF: {name}")
            continue

        data = path.read_bytes()
        sha256 = hashlib.sha256(data).hexdigest()
        doc = pymupdf.open(path)
        reader = PdfReader(str(path))
        page_texts = [(page.get_text("text") or "") for page in doc]
        full_text = "\n".join(page_texts)
        page_char_counts = [len(x.strip()) for x in page_texts]
        overflow = []
        fonts = set()
        vector_drawings = 0

        for page_no, page in enumerate(doc, 1):
            vector_drawings += len(page.get_drawings())
            for font in page.get_fonts(full=True):
                if len(font) > 3:
                    fonts.add(str(font[3]))
            for block in page.get_text("dict").get("blocks", []):
                for line in block.get("lines", []):
                    for span in line.get("spans", []):
                        x0, y0, x1, y1 = span["bbox"]
                        if x0 < -1 or y0 < -1 or x1 > page.rect.width + 1 or y1 > page.rect.height + 1:
                            overflow.append({
                                "page": page_no,
                                "text": span["text"][:80],
                                "bbox": [round(v, 1) for v in (x0, y0, x1, y1)],
                                "page_size": [round(page.rect.width, 1), round(page.rect.height, 1)],
                            })

        link_annotations = sum(
            1 for page in reader.pages
            for annot_ref in page.get("/Annots", [])
            if annot_ref.get_object().get("/Subtype") == "/Link"
        )
        declared_item = declared.get(name, {})
        checks = {
            "sha256_matches_manifest": sha256 == declared_item.get("sha256"),
            "bytes_match_manifest": len(data) == declared_item.get("bytes"),
            "page_count_matches_both_readers": len(doc) == len(reader.pages) == declared_item.get("page_count"),
            "all_pages_nonempty": bool(page_char_counts) and all(n > 0 for n in page_char_counts),
            "text_extractable": bool(full_text.strip()),
            "no_raw_markdown_links": not re.search(r"\]\(https?://", full_text),
            "no_out_of_bounds_text": len(overflow) == 0,
            "cjk_font_present": any("STSong" in f or "Song" in f for f in fonts),
            "link_annotations_match_manifest": link_annotations == declared_item.get("link_annotations"),
            "tounicode_count_positive": declared_item.get("tounicode_font_instances", 0) > 0,
        }
        for check, passed in checks.items():
            if not passed:
                failures.append(f"{name}: {check} failed")

        if render_dir:
            for page_index in SAMPLES[name]:
                if page_index < len(doc):
                    pix = doc[page_index].get_pixmap(matrix=pymupdf.Matrix(1.5, 1.5), alpha=False)
                    pix.save(render_dir / f"{Path(name).stem}-p{page_index + 1:02d}.png")

        results.append({
            "file": name,
            "bytes": len(data),
            "sha256": sha256,
            "pymupdf_pages": len(doc),
            "pypdf_pages": len(reader.pages),
            "page_char_counts": page_char_counts,
            "fonts": sorted(fonts),
            "vector_drawings": vector_drawings,
            "link_annotations": link_annotations,
            "out_of_bounds_text_spans": len(overflow),
            "checks": checks,
        })

    output = {
        "validator": "scripts/validate_01g_g7_pdf.py",
        "pdf_dir": str(pdf_dir),
        "render_dir": str(render_dir) if render_dir else None,
        "status": "pass" if not failures else "fail",
        "failures": failures,
        "results": results,
    }
    print(json.dumps(output, ensure_ascii=False, indent=2))
    if failures:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
