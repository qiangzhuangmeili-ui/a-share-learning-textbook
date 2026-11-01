#!/usr/bin/env python3
"""Build 01-G student PDFs with ReportLab Platypus and SVG vector rendering.

Requires: reportlab and svglib. Uses ReportLab's built-in STSong-Light CID font
for Simplified Chinese. This script builds candidate PDFs only; it does not publish.
"""
from pathlib import Path
import argparse, hashlib, html, json, re

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle,
    Flowable, KeepTogether, HRFlowable
)
try:
    from svglib.svglib import svg2rlg
    from reportlab.graphics import renderPDF
except ImportError as exc:
    raise RuntimeError("Install svglib to render the two source SVG diagrams into the PDF.") from exc

FONT = "STSong-Light"
pdfmetrics.registerFont(UnicodeCIDFont(FONT))
PAGE_W, PAGE_H = A4
LEFT = RIGHT = 18 * mm
TOP = 18 * mm
BOTTOM = 18 * mm
WIDTH = PAGE_W - LEFT - RIGHT

def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(("blob %d\\0" % len(data)).encode() + data).hexdigest()

def inline_md(text: str) -> str:
    s = html.escape(text, quote=False)
    s = re.sub(r"\\*\\*(.+?)\\*\\*", r"<b>\\1</b>", s)
    s = re.sub(r"(?<!\\*)\\*([^*]+)\\*(?!\\*)", r"<i>\\1</i>", s)
    s = re.sub(r"`([^`]+)`", r"<font color='#44566a'>\\1</font>", s)
    s = re.sub(r"\\[(\\d+(?:[,\\-–]\\d+)*)\\]", r"<super>[\\1]</super>", s)
    return s

def make_styles():
    return {
        "title": ParagraphStyle("title", fontName=FONT, fontSize=19, leading=27, spaceAfter=12, keepWithNext=True),
        "h2": ParagraphStyle("h2", fontName=FONT, fontSize=15, leading=21, textColor=colors.HexColor("#234f75"), spaceBefore=12, spaceAfter=7, keepWithNext=True),
        "h3": ParagraphStyle("h3", fontName=FONT, fontSize=12, leading=17, textColor=colors.HexColor("#234f75"), spaceBefore=8, spaceAfter=5, keepWithNext=True),
        "body": ParagraphStyle("body", fontName=FONT, fontSize=10.2, leading=16, spaceAfter=7, wordWrap="CJK"),
        "small": ParagraphStyle("small", fontName=FONT, fontSize=8.5, leading=12, spaceAfter=5, wordWrap="CJK"),
        "bullet": ParagraphStyle("bullet", fontName=FONT, fontSize=9.8, leading=15, leftIndent=12, firstLineIndent=-10, spaceAfter=4, wordWrap="CJK"),
        "table": ParagraphStyle("table", fontName=FONT, fontSize=8.1, leading=11.5, wordWrap="CJK"),
        "tablehead": ParagraphStyle("tablehead", fontName=FONT, fontSize=8.3, leading=12, wordWrap="CJK"),
        "card": ParagraphStyle("card", fontName=FONT, fontSize=10, leading=15, spaceAfter=5, wordWrap="CJK"),
    }

class SVGFlowable(Flowable):
    def __init__(self, drawing, max_width=WIDTH, max_height=210*mm):
        super().__init__()
        self.drawing = drawing
        w = max(float(drawing.width or 1), 1)
        h = max(float(drawing.height or 1), 1)
        self.scale = min(max_width / w, max_height / h, 1.0)
        self.width = w * self.scale
        self.height = h * self.scale
    def draw(self):
        self.canv.saveState()
        self.canv.scale(self.scale, self.scale)
        renderPDF.draw(self.drawing, self.canv, 0, 0)
        self.canv.restoreState()

def parse_markdown(md: str, root: Path, styles, include_svg=True):
    lines = md.splitlines()
    story, i, para = [], 0, []
    def flush():
        nonlocal para
        if para:
            text = " ".join(x.strip() for x in para).strip()
            if text:
                story.append(Paragraph(inline_md(text), styles["body"]))
            para = []
    while i < len(lines):
        raw = lines[i].rstrip()
        text = raw.strip()
        if not text or text.startswith("<!--"):
            flush(); i += 1; continue
        if text.startswith('<a id='):
            i += 1; continue
        image = re.match(r'^!\\[([^\\]]*)\\]\\(([^)]+)\\)$', text)
        if image:
            flush()
            alt, rel = image.group(1), image.group(2)
            story.append(Paragraph("图示：" + html.escape(alt) + "。", styles["small"]))
            if include_svg:
                svg_path = root / "lessons/unit-01" / rel
                drawing = svg2rlg(str(svg_path))
                if drawing is None:
                    raise RuntimeError("SVG could not be parsed: " + str(svg_path))
                story.extend([SVGFlowable(drawing), Spacer(1, 8)])
            i += 1; continue
        heading = re.match(r'^(#{1,4})\\s+(.*)$', raw)
        if heading:
            flush()
            level = len(heading.group(1))
            style = styles["title"] if level == 1 else styles["h2"] if level == 2 else styles["h3"]
            story.append(Paragraph(inline_md(heading.group(2)), style))
            i += 1; continue
        if text == "---":
            flush(); story.append(HRFlowable(width="100%", thickness=.5, color=colors.HexColor("#ccd5df"), spaceBefore=5, spaceAfter=8)); i += 1; continue
        if text.startswith("|"):
            flush(); rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                row = [x.strip() for x in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{3,}:?", x.replace(" ", "")) for x in row):
                    rows.append(row)
                i += 1
            if rows:
                cols = max(len(x) for x in rows)
                data = []
                for ri, row in enumerate(rows):
                    row = row + [""] * (cols-len(row))
                    data.append([Paragraph(inline_md(cell), styles["tablehead"] if ri == 0 else styles["table"]) for cell in row])
                table = Table(data, colWidths=[WIDTH/cols]*cols, repeatRows=1, hAlign="LEFT")
                table.setStyle(TableStyle([
                    ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#eaf0f5")),
                    ("GRID",(0,0),(-1,-1),.45,colors.HexColor("#c6cfd9")),
                    ("VALIGN",(0,0),(-1,-1),"TOP"),
                    ("LEFTPADDING",(0,0),(-1,-1),5),("RIGHTPADDING",(0,0),(-1,-1),5),
                    ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5)
                ]))
                story.extend([Spacer(1,4), table, Spacer(1,8)])
            continue
        if re.match(r'^[-*]\\s+', text):
            flush()
            while i < len(lines) and re.match(r'^\\s*[-*]\\s+', lines[i]):
                item = re.sub(r'^\\s*[-*]\\s+', '', lines[i]).strip()
                story.append(Paragraph("• " + inline_md(item), styles["bullet"]))
                i += 1
            continue
        if re.match(r'^\\d+\\.\\s+', text):
            flush()
            while i < len(lines) and re.match(r'^\\s*\\d+\\.\\s+', lines[i]):
                m = re.match(r'^\\s*(\\d+)\\.\\s+(.*)$', lines[i])
                story.append(Paragraph(m.group(1) + ". " + inline_md(m.group(2)), styles["bullet"]))
                i += 1
            continue
        para.append(raw); i += 1
    flush()
    return story

def parse_cards(data, styles):
    story = [Paragraph("01-G 学生自检卡", styles["title"]),
             Paragraph("以下卡片不含答案或评分密钥。先独立作答，再按提示回看教材。", styles["body"])]
    for idx, card in enumerate(data.get("cards", []), 1):
        story.append(KeepTogether([
            Paragraph("自检卡 %d｜预计 %s 分钟" % (idx, card.get("estimated_minutes", "—")), styles["h3"]),
            Paragraph("<b>任务：</b>" + html.escape(card.get("front", "")), styles["card"]),
            Paragraph("<b>提示：</b>" + html.escape(card.get("hint", "")), styles["card"]),
            Paragraph("<b>完成后自查：</b>" + html.escape(card.get("feedback_strategy", "")), styles["small"]),
            HRFlowable(width="100%", thickness=.45, color=colors.HexColor("#d0d7e0"), spaceBefore=4, spaceAfter=8)
        ]))
    return story

def page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(colors.HexColor("#5b6572"))
    canvas.setFont(FONT, 8)
    canvas.drawString(LEFT, PAGE_H-10*mm, "股票知识学习｜01-G 知识整合与综合验收")
    canvas.setStrokeColor(colors.HexColor("#d7dde5"))
    canvas.line(LEFT, PAGE_H-12*mm, PAGE_W-RIGHT, PAGE_H-12*mm)
    canvas.line(LEFT, 12*mm, PAGE_W-RIGHT, 12*mm)
    canvas.drawRightString(PAGE_W-RIGHT, 7*mm, "学生候选版 · 第 %s 页" % doc.page)
    canvas.restoreState()

def build_pdf(path, story, title):
    doc = SimpleDocTemplate(str(path), pagesize=A4, rightMargin=RIGHT, leftMargin=LEFT,
                            topMargin=TOP+5*mm, bottomMargin=BOTTOM+3*mm, title=title,
                            author="股票知识学习")
    doc.build(story, onFirstPage=page, onLaterPages=page)
    data = path.read_bytes()
    return {"file": path.name, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(),
            "page_count": len(re.findall(rb"/Type\\s*/Page\\b", data))}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    root, out = Path(args.root), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    styles = make_styles()
    lesson = (root/"lessons/unit-01/01-G.md").read_text(encoding="utf-8")
    assessment = (root/"assessment/unit-01/01-G.md").read_text(encoding="utf-8")
    cards = json.loads((root/"cards/unit-01/01-G.json").read_text(encoding="utf-8"))
    results = []
    results.append(build_pdf(out/"01-G-教材.pdf", parse_markdown(lesson, root, styles, True), "01-G 教材"))
    results.append(build_pdf(out/"01-G-课后练习.pdf", parse_markdown(assessment, root, styles, False), "01-G 课后练习"))
    results.append(build_pdf(out/"01-G-自检卡.pdf", parse_cards(cards, styles), "01-G 自检卡"))
    combined = [Paragraph("01-G 完整学习材料", styles["title"]),
                Paragraph("学生版合订本；不含教师答案或评分密钥。", styles["body"])]
    combined += parse_markdown(lesson, root, styles, True)
    combined += [PageBreak(), Paragraph("单元综合验收", styles["title"])]
    combined += parse_markdown(assessment, root, styles, False)
    combined += [PageBreak()] + parse_cards(cards, styles)
    results.append(build_pdf(out/"01-G-完整学习材料.pdf", combined, "01-G 完整学习材料"))
    manifest = {
        "lesson_id":"01-G", "build_stage":"G7 candidate", "renderer":"ReportLab Platypus",
        "cjk_font":"STSong-Light CIDFont", "svg_renderer":"svglib + ReportLab renderPDF",
        "source_fingerprints":{
            "lesson":git_blob_sha((root/"lessons/unit-01/01-G.md").read_bytes()),
            "assessment":git_blob_sha((root/"assessment/unit-01/01-G.md").read_bytes()),
            "cards":git_blob_sha((root/"cards/unit-01/01-G.json").read_bytes())
        },
        "outputs":results, "release_status":"candidate-not-released",
        "answer_isolation":"Student PDFs contain no teacher answer key or scoring rubric."
    }
    (out/"pdf-build-manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\\n",encoding="utf-8")
    print(json.dumps(manifest,ensure_ascii=False,indent=2))

if __name__ == "__main__":
    main()
