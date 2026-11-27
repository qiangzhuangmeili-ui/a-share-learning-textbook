#!/usr/bin/env python3
"""Reproducible private G7 static package builder for lesson 02-B.

Run from the repository root:
  python tools/build_02B_static.py --root . --out finished-lessons/02-B

Dependencies: mistune, reportlab, cairosvg, beautifulsoup4, pypdf.
PDFs are built with ReportLab Platypus and the built-in STSong-Light CID font.
"""
from __future__ import annotations
import argparse, csv, hashlib, html, json, re, zipfile
from collections import defaultdict
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

import mistune
import cairosvg
from bs4 import BeautifulSoup
from pypdf import PdfReader
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, ListFlowable, ListItem,
    LongTable, Table, TableStyle, HRFlowable, Image, Preformatted, KeepTogether
)

VERSION = "1.0.0"
BUILD_DATE = "2026-11-27"
SOURCE_CUTOFF = "2026-11-26"
G6_REVIEW_SHA = "75ccd211f1df5a1fe892b85684cb6b72cc942112"
SOURCE_GIT_BLOBS = {
    "lessons/unit-02/02-B.md": "f40ee9fad00179e2c0ab3461992c04e4123737e9",
    "assessment/unit-02/02-B.md": "eb4f68d1e9525353fa3db271c19fb898a2cbb307",
    "cards/unit-02/02-B.json": "2a3aa96d63b18b9633864eeae3e4041d3cf80a02",
    "figures/unit-02/02-B-shareholder-rights.svg": "2267546d4a349f3322cee77e21db6eea0edda160",
    "curriculum/nodes-02.csv": "a5fdcded0d6c53351befdc376b4cb8eacc9ec83f",
    "curriculum/edges-02.csv": "33daebee6b59c32072fba27f724547b72e92a971",
    "reviews/02-B-g5-item-map.csv": "a4b6c733fb4f392c60c60aff918c4cf7fc8b513f",
    "reviews/02-B-g6-targeted-rereview-20261127.md": G6_REVIEW_SHA,
    "curriculum/nodes-01.csv": "ef484b9e63c20ba872b70686226ec64d7a78cdb2",
    "curriculum/edges-01.csv": "6fdaab5bf4bffa77b0e42ed8049464a8a75f5832",
    "sources/sources.csv": "00289a00dacffcfa0e041b011dc9657e986e0f6e"
}

CSS = r"""
:root{--ink:#1f2937;--muted:#64748b;--line:#dbe2ea;--paper:#fff;--wash:#f6f8fb;--accent:#234e70}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--wash);color:var(--ink);font-family:system-ui,-apple-system,"Noto Sans CJK SC","Microsoft YaHei",sans-serif;line-height:1.75}
.site-header{background:#fff;border-bottom:1px solid var(--line);position:sticky;top:0;z-index:10}
.header-inner{max-width:1080px;margin:auto;padding:12px 22px;display:flex;gap:18px;align-items:center;justify-content:space-between;flex-wrap:wrap}
.brand{font-weight:750;color:var(--ink);text-decoration:none}
nav{display:flex;gap:12px;flex-wrap:wrap}
nav a{color:var(--accent);text-decoration:none;font-size:.94rem}
main{max-width:920px;margin:28px auto;padding:34px 42px;background:var(--paper);border:1px solid var(--line);border-radius:14px;box-shadow:0 4px 18px rgba(15,23,42,.04)}
h1,h2,h3,h4{line-height:1.35;color:#172033}
h1{font-size:2rem;margin:0 0 1.1rem}
h2{font-size:1.48rem;margin:2.2rem 0 .8rem;padding-bottom:.35rem;border-bottom:1px solid var(--line)}
h3{font-size:1.18rem;margin:1.5rem 0 .55rem}
p,li{font-size:1rem}
a{color:#145b91;overflow-wrap:anywhere}
table{width:100%;border-collapse:collapse;margin:1rem 0;font-size:.93rem}
th,td{border:1px solid var(--line);padding:9px 11px;text-align:left;vertical-align:top}
th{background:#f0f4f8}
blockquote{margin:1.2rem 0;padding:.7rem 1rem;border-left:4px solid #94a3b8;background:#f8fafc;color:#475569}
hr{border:0;border-top:1px solid var(--line);margin:1.8rem 0}
img{max-width:100%;height:auto;display:block;margin:1.2rem auto}
.callout{border:1px solid var(--line);background:#f8fafc;border-radius:10px;padding:12px 16px;margin:1rem 0}
.card{border:1px solid var(--line);border-radius:12px;padding:18px 20px;margin:16px 0;background:#fff}
.card h2{font-size:1.15rem;border:0;margin:0 0 .5rem;padding:0}
.card-meta{color:var(--muted);font-size:.88rem}
.card-front{font-size:1.02rem;font-weight:600}
details{border-top:1px solid var(--line);margin-top:12px;padding-top:10px}
summary{cursor:pointer;color:var(--accent);font-weight:650}
footer{max-width:920px;margin:0 auto 36px;padding:0 18px;color:var(--muted);font-size:.84rem;text-align:center}
.kicker{color:var(--muted);font-size:.9rem}
@media(max-width:640px){main{margin:12px;padding:22px 17px;border-radius:8px}h1{font-size:1.55rem}h2{font-size:1.25rem}table{font-size:.82rem}th,td{padding:6px 7px}}
@media print{body{background:#fff}.site-header,footer{display:none}main{max-width:none;margin:0;padding:0;border:0;box-shadow:none}.card{break-inside:avoid}a{color:inherit;text-decoration:none}}
"""

def sha256(path: Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def read_csv(path: Path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def write_csv(path: Path, rows, fields):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore")
        w.writeheader(); w.writerows(rows)

def inline_markup(tokens):
    out=[]
    for t in tokens or []:
        typ=t.get("type"); raw=t.get("raw",""); children=t.get("children",[])
        if typ=="text": out.append(xml_escape(raw))
        elif typ=="strong": out.append("<b>"+inline_markup(children)+"</b>")
        elif typ=="emphasis": out.append("<i>"+inline_markup(children)+"</i>")
        elif typ=="strikethrough": out.append("<strike>"+inline_markup(children)+"</strike>")
        elif typ=="codespan": out.append('<font name="Courier" backColor="#eef2f6">'+xml_escape(raw)+'</font>')
        elif typ=="link":
            href=xml_escape(t.get("attrs",{}).get("url",""), {'"':"&quot;"})
            out.append(f'<link href="{href}" color="#145b91">'+inline_markup(children)+"</link>")
        elif typ=="softbreak": out.append(" ")
        elif typ=="linebreak": out.append("<br/>")
        elif typ=="image": out.append(xml_escape("".join(x.get("raw","") for x in children)))
        elif typ in ("inline_html","inline_math"): continue
        else:
            if children: out.append(inline_markup(children))
            elif raw: out.append(xml_escape(raw))
    return "".join(out)

def blocks_to_flowables(tokens, styles, available_width, image_png=None):
    story=[]
    for t in tokens:
        typ=t.get("type"); children=t.get("children",[])
        if typ=="blank_line": continue
        if typ=="heading":
            level=t.get("attrs",{}).get("level",2)
            style=styles["H1"] if level==1 else styles["H2"] if level==2 else styles["H3"]
            story.append(Paragraph(inline_markup(children),style)); continue
        if typ=="paragraph":
            if any(x.get("type")=="image" for x in children):
                text_parts=[]
                for x in children:
                    if x.get("type")=="image":
                        if text_parts:
                            story.append(Paragraph(inline_markup(text_parts),styles["Body"])); text_parts=[]
                        if image_png and Path(image_png).exists():
                            im=Image(str(image_png)); im._restrictSize(available_width*0.86,360)
                            im.hAlign="CENTER"; story.append(Spacer(1,6)); story.append(im); story.append(Spacer(1,6))
                        else: story.append(Paragraph("图示："+inline_markup(x.get("children",[])),styles["Body"]))
                    else: text_parts.append(x)
                if text_parts: story.append(Paragraph(inline_markup(text_parts),styles["Body"]))
            else: story.append(Paragraph(inline_markup(children),styles["Body"]))
            continue
        if typ=="list":
            ordered=t.get("attrs",{}).get("ordered",False)
            for idx,li in enumerate(children,1):
                first=True
                for sub in li.get("children",[]):
                    if sub.get("type") in ("block_text","paragraph"):
                        prefix=(f"{idx}. " if ordered and first else ("— " if not ordered and first else ""))
                        story.append(Paragraph(prefix+inline_markup(sub.get("children",[])),styles["ListBody"]))
                        first=False
                    elif sub.get("type")=="list":
                        story.extend(blocks_to_flowables([sub],styles,available_width,image_png))
            story.append(Spacer(1,3)); continue
        if typ=="table":
            rows=[]
            for group in children:
                if group.get("type")=="table_head":
                    rows.append([Paragraph(inline_markup(c.get("children",[])),styles["TableHead"]) for c in group.get("children",[])])
                elif group.get("type")=="table_body":
                    for row in group.get("children",[]):
                        rows.append([Paragraph(inline_markup(c.get("children",[])),styles["TableCell"]) for c in row.get("children",[])])
            if rows:
                n=max(len(r) for r in rows)
                tab=LongTable(rows,colWidths=[available_width/n]*n,repeatRows=1,hAlign="LEFT",splitByRow=1)
                tab.setStyle(TableStyle([
                    ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#edf2f7")),
                    ("TEXTCOLOR",(0,0),(-1,0),colors.HexColor("#1f2937")),
                    ("GRID",(0,0),(-1,-1),0.45,colors.HexColor("#cbd5e1")),
                    ("VALIGN",(0,0),(-1,-1),"TOP"),
                    ("LEFTPADDING",(0,0),(-1,-1),5),("RIGHTPADDING",(0,0),(-1,-1),5),
                    ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5)
                ]))
                story.extend([Spacer(1,5),tab,Spacer(1,9)])
            continue
        if typ=="block_quote":
            inner=blocks_to_flowables(children,styles,available_width-16,image_png)
            if inner:
                tab=Table([[inner]],colWidths=[available_width])
                tab.setStyle(TableStyle([
                    ("BACKGROUND",(0,0),(-1,-1),colors.HexColor("#f3f6f9")),
                    ("BOX",(0,0),(-1,-1),0.4,colors.HexColor("#cbd5e1")),
                    ("LEFTPADDING",(0,0),(-1,-1),10),("RIGHTPADDING",(0,0),(-1,-1),8),
                    ("TOPPADDING",(0,0),(-1,-1),8),("BOTTOMPADDING",(0,0),(-1,-1),8)
                ]))
                story.extend([tab,Spacer(1,8)])
            continue
        if typ=="thematic_break":
            story.extend([Spacer(1,4),HRFlowable(width="100%",thickness=.6,color=colors.HexColor("#cbd5e1")),Spacer(1,8)])
            continue
        if typ=="block_code": story.append(Preformatted(t.get("raw",""),styles["Code"])); continue
        if typ=="block_html": continue
    return story

def make_styles():
    pdfmetrics.registerFont(UnicodeCIDFont("STSong-Light"))
    ss=getSampleStyleSheet()
    return {
        "H1":ParagraphStyle("ZH_H1",parent=ss["Title"],fontName="STSong-Light",fontSize=19,leading=27,textColor=colors.HexColor("#172033"),spaceAfter=14,wordWrap="CJK"),
        "H2":ParagraphStyle("ZH_H2",parent=ss["Heading2"],fontName="STSong-Light",fontSize=14,leading=20,textColor=colors.HexColor("#1e3a5f"),spaceBefore=13,spaceAfter=7,wordWrap="CJK"),
        "H3":ParagraphStyle("ZH_H3",parent=ss["Heading3"],fontName="STSong-Light",fontSize=11.5,leading=17,textColor=colors.HexColor("#334155"),spaceBefore=9,spaceAfter=5,wordWrap="CJK"),
        "Body":ParagraphStyle("ZH_Body",parent=ss["BodyText"],fontName="STSong-Light",fontSize=9.3,leading=15,textColor=colors.HexColor("#222b36"),spaceAfter=6,wordWrap="CJK",allowWidows=0,allowOrphans=0),
        "ListBody":ParagraphStyle("ZH_ListBody",parent=ss["BodyText"],fontName="STSong-Light",fontSize=9.3,leading=15,textColor=colors.HexColor("#222b36"),leftIndent=12,firstLineIndent=-12,spaceAfter=4,wordWrap="CJK"),
        "TableHead":ParagraphStyle("ZH_TableHead",parent=ss["BodyText"],fontName="STSong-Light",fontSize=7.6,leading=10,spaceAfter=0,wordWrap="CJK"),
        "TableCell":ParagraphStyle("ZH_TableCell",parent=ss["BodyText"],fontName="STSong-Light",fontSize=7.2,leading=9.4,spaceAfter=0,wordWrap="CJK"),
        "Code":ParagraphStyle("ZH_Code",parent=ss["Code"],fontName="STSong-Light",fontSize=8,leading=11),
        "Small":ParagraphStyle("ZH_Small",parent=ss["BodyText"],fontName="STSong-Light",fontSize=8,leading=12,textColor=colors.HexColor("#64748b"),wordWrap="CJK")
    }

def page_decor(canvas, doc):
    canvas.saveState()
    canvas.setFont("STSong-Light",8); canvas.setFillColor(colors.HexColor("#64748b"))
    canvas.drawString(42,A4[1]-30,"02-B｜股东权利、义务与治理基础")
    canvas.drawRightString(A4[0]-42,24,f"私有学生版构建候选｜第 {doc.page} 页")
    canvas.setStrokeColor(colors.HexColor("#dbe2ea")); canvas.line(42,A4[1]-37,A4[0]-42,A4[1]-37)
    canvas.restoreState()

def markdown_flowables(md_text,styles,width,image_png=None):
    parser=mistune.create_markdown(renderer="ast",plugins=["table"])
    return blocks_to_flowables(parser(md_text),styles,width,image_png)

def make_pdf(path,sections,title,image_png=None):
    styles=make_styles()
    story=[Paragraph("版本 v"+VERSION+"｜构建日期 "+BUILD_DATE+"｜法规来源核对截至 "+SOURCE_CUTOFF,styles["Small"]),Spacer(1,10)]
    width=A4[0]-92
    for i,(label,kind,content) in enumerate(sections):
        if i: story.append(PageBreak())
        if kind=="markdown": story.extend(markdown_flowables(content,styles,width,image_png))
        elif kind=="cards":
            story.append(Paragraph(xml_escape(title if i==0 else label),styles["H1"]))
            for card in content["cards"]:
                block=[Paragraph(xml_escape(card["card_id"]+"｜"+card["node_id"]),styles["H3"]),
                    Paragraph(xml_escape(card["front"]),styles["Body"]),
                    Paragraph("<b>提示：</b>"+xml_escape(card["hint"]),styles["Body"]),
                    Paragraph("<b>完成独立作答后自检：</b>",styles["Body"])]
                for criterion in card.get("pass_criteria",[]): block.append(Paragraph("— "+xml_escape(criterion),styles["Body"]))
                block.append(Paragraph("<b>常见错误：</b> "+xml_escape("；".join(card.get("common_errors",[]))),styles["Small"]))
                story.append(KeepTogether(block)); story.append(Spacer(1,12))
    doc=SimpleDocTemplate(str(path),pagesize=A4,rightMargin=46,leftMargin=46,topMargin=52,bottomMargin=42,title=title,author="A-share Learning Project")
    doc.build(story,onFirstPage=page_decor,onLaterPages=page_decor)

def build_graph(root,out):
    (out/"data").mkdir(parents=True,exist_ok=True)
    nodes=[]
    for rel in ("curriculum/nodes-01.csv","curriculum/nodes-02.csv"): nodes.extend(read_csv(root/rel))
    edges=[]
    for rel in ("curriculum/edges-01.csv","curriculum/edges-02.csv"): edges.extend(read_csv(root/rel))
    ids=[n["node_id"] for n in nodes]
    assert len(ids)==len(set(ids)) and len(nodes)==27
    idset=set(ids); requires=defaultdict(list)
    for e in edges:
        assert e["source_id"] in idset and e["target_id"] in idset, f"missing endpoint: {e}"
        assert e["source_id"]!=e["target_id"]
        assert e["relation"] in {"requires","related_to","contrasts_with","applies_to"}
        if e["relation"]=="requires": requires[e["source_id"]].append(e["target_id"])
    state={}
    def visit(v):
        if state.get(v)==1: raise AssertionError("cycle in requires: "+v)
        if state.get(v)==2:return
        state[v]=1
        for nxt in requires[v]:visit(nxt)
        state[v]=2
    for node_id in ids:visit(node_id)
    req_count=sum(map(len,requires.values()))
    assert len(edges)==45 and req_count==37
    graph={"version":"02-B-v"+VERSION,"nodes":nodes,"edges":edges}
    (out/"data/graph.json").write_text(json.dumps(graph,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    for rel in ("curriculum/nodes-01.csv","curriculum/nodes-02.csv","curriculum/edges-01.csv","curriculum/edges-02.csv"):
        (out/"data"/Path(rel).name).write_bytes((root/rel).read_bytes())
    source_rows=read_csv(root/"sources/sources.csv")
    needed=set()
    for n in nodes:needed.update(filter(None,n.get("source_ids","").split(";")))
    selected=[r for r in source_rows if r["source_id"] in needed]
    found={r["source_id"] for r in selected}
    assert needed==found,f"unresolved source IDs: {sorted(needed-found)}"
    write_csv(out/"data/source-registry.csv",selected,["source_id","title","publisher","url","published_date","accessed_date","jurisdiction","locator"])
    return {"nodes":len(nodes),"edges":len(edges),"requires_edges":req_count,"source_records":len(selected)}

def build_html(root,out,cards_obj):
    md_html=mistune.create_markdown(plugins=["table"],escape=False)
    lesson=(root/"lessons/unit-02/02-B.md").read_text(encoding="utf-8")
    assessment=(root/"assessment/unit-02/02-B.md").read_text(encoding="utf-8")
    lesson=lesson.replace("../../figures/unit-02/02-B-shareholder-rights.svg","assets/02-B-shareholder-rights.svg")
    assessment=re.sub(r"<!--\s*assessment_id:\s*(Q-02-B-[0-9]{2})\s*-->",r'<a id="\1"></a>',assessment)
    lhtml=md_html(lesson); ahtml=md_html(assessment)
    lhtml=re.sub(r'<a href="(https?://[^"]+)"',r'<a href="\1" target="_blank" rel="noopener noreferrer"',lhtml)
    ahtml=re.sub(r'<a href="(https?://[^"]+)"',r'<a href="\1" target="_blank" rel="noopener noreferrer"',ahtml)
    nav='<header class="site-header"><div class="header-inner"><a class="brand" href="index.html">02-B｜股东权利与治理</a><nav><a href="index.html">教材</a><a href="assessment.html">课后练习</a><a href="self-check.html">六张自检卡</a></nav></div></header>'
    footer=f'<footer>02-B 私有学生版构建候选 v{VERSION}｜法规核对截至 {SOURCE_CUTOFF}｜非公开发布版本</footer>'
    def page(title,body):
        return f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><meta name="description" content="A股学习课程02-B：股东权利、义务与公司治理基础"><title>{html.escape(title)}</title><link rel="stylesheet" href="styles.css"></head><body>{nav}<main><p class="kicker">A股学习课程｜02-B｜版本 v{VERSION}</p>{body}</main>{footer}</body></html>"""
    (out/"index.html").write_text(page("02-B 股东能做什么：权利、义务与治理基础",lhtml),encoding="utf-8")
    (out/"assessment.html").write_text(page("02-B 课后练习与自检",ahtml),encoding="utf-8")
    cards_html=[]
    for card in cards_obj["cards"]:
        criteria="".join(f"<li>{html.escape(x)}</li>" for x in card.get("pass_criteria",[]))
        errors="".join(f"<li>{html.escape(x)}</li>" for x in card.get("common_errors",[]))
        cards_html.append(f"""<section class="card" id="{html.escape(card["card_id"])}"><p class="card-meta">{html.escape(card["card_id"])}｜{html.escape(card["node_id"])}｜难度 {card["difficulty"]}｜预计 {card["estimated_minutes"]} 分钟</p><h2>{html.escape(card["kind"])}</h2><p class="card-front">{html.escape(card["front"])}</p><details><summary>查看提示</summary><p>{html.escape(card["hint"])}</p></details><details><summary>完成独立作答后展开自检标准</summary><ul>{criteria}</ul><p><b>常见错误</b></p><ul>{errors}</ul></details><p class="card-meta"><a href="index.html#node-{html.escape(card["node_id"])}">回到对应知识节点</a></p></section>""")
    card_body='<h1>02-B 六张学生自检卡</h1><div class="callout"><b>使用规则：</b>先独立作答，再展开自检标准。静态网页不能技术性强制提交后才显示反馈；本页不含教师参考答案或评分密钥，正式提交后反馈门控仍需由学习平台实现。</div>'+''.join(cards_html)
    (out/"self-check.html").write_text(page("02-B 六张学生自检卡",card_body),encoding="utf-8")
    (out/"styles.css").write_text(CSS.strip()+"\n",encoding="utf-8")
    (out/"assets").mkdir(parents=True,exist_ok=True)
    (out/"assets/02-B-shareholder-rights.svg").write_bytes((root/"figures/unit-02/02-B-shareholder-rights.svg").read_bytes())
    return {"html_pages":3}

def validate_html(out):
    errors=[]; pages=["index.html","assessment.html","self-check.html"]
    soups={p:BeautifulSoup((out/p).read_text(encoding="utf-8"),"html.parser") for p in pages}
    for p,soup in soups.items():
        for img in soup.find_all("img"):
            if not img.get("alt"):errors.append(f"{p}: image missing alt")
            src=img.get("src","")
            if src and not (out/src).exists():errors.append(f"{p}: missing image {src}")
        for a in soup.find_all("a",href=True):
            href=a["href"]
            if href.startswith(("https://","http://","mailto:")):continue
            path,_,frag=href.partition("#"); target=(out/path) if path else out/p
            if not target.exists():errors.append(f"{p}: missing link target {href}")
            elif frag:
                ts=soups.get(path) if path in soups else BeautifulSoup(target.read_text(encoding="utf-8"),"html.parser")
                if ts and not ts.find(id=frag):errors.append(f"{p}: missing anchor {href}")
    for a in ["node-K-02-B-01","node-K-02-B-02","node-K-02-B-03"]:
        if not soups["index.html"].find(id=a):errors.append("index missing "+a)
    for q in ["Q-02-B-01","Q-02-B-02","Q-02-B-03"]:
        if not soups["assessment.html"].find(id=q):errors.append("assessment missing "+q)
    if len(soups["self-check.html"].select("section.card"))!=6:errors.append("self-check card count != 6")
    if errors:raise AssertionError("; ".join(errors))
    return {"local_links":"pass","lesson_anchors":3,"assessment_anchors":3,"cards":6,"image_alt":"pass"}

def validate_pdfs(out):
    results={}
    for p in sorted(out.glob("*.pdf")):
        reader=PdfReader(str(p)); texts=[page.extract_text() or "" for page in reader.pages]
        nonempty=sum(bool(t.strip()) for t in texts)
        assert len(reader.pages)>0 and nonempty==len(reader.pages),f"PDF empty page: {p.name}"
        full="\n".join(texts)
        assert "股东" in full or "自检卡" in full,f"PDF text extraction failed: {p.name}"
        assert "\ufffd" not in full,f"replacement char in {p.name}"
        results[p.name]={"pages":len(reader.pages),"text_pages":nonempty,"bytes":p.stat().st_size}
    assert len(results)==4,f"expected 4 PDFs, got {len(results)}"
    return results

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--root",default="."); ap.add_argument("--out",default="finished-lessons/02-B")
    args=ap.parse_args(); root=Path(args.root).resolve(); out=Path(args.out).resolve(); out.mkdir(parents=True,exist_ok=True)
    cards_obj=json.loads((root/"cards/unit-02/02-B.json").read_text(encoding="utf-8"))
    lesson=(root/"lessons/unit-02/02-B.md").read_text(encoding="utf-8")
    assessment=(root/"assessment/unit-02/02-B.md").read_text(encoding="utf-8")
    assert len(cards_obj["cards"])==6
    assert all(c.get("answer_ref") is None and c.get("rubric_ref") is None for c in cards_obj["cards"])
    assert not re.search(r"连续\s*180日|3%以上",assessment),"assessment numeric answer leakage detected"
    source_dir=out/"source"; source_dir.mkdir(parents=True,exist_ok=True)
    for old_file in source_dir.iterdir():
        if old_file.is_file():old_file.unlink()
    source_map={"lessons/unit-02/02-B.md":"source/lesson-02-B.md","assessment/unit-02/02-B.md":"source/assessment-02-B.md","cards/unit-02/02-B.json":"source/cards-02-B.json"}
    for rel,dest_rel in source_map.items():
        dest=out/dest_rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes((root/rel).read_bytes())
    graph_stats=build_graph(root,out); html_stats=build_html(root,out,cards_obj)
    make_styles(); image_png=out/"assets/02-B-shareholder-rights.png"
    cairosvg.svg2png(url=str(out/"assets/02-B-shareholder-rights.svg"),write_to=str(image_png),output_width=1200)
    make_pdf(out/"02-B-textbook.pdf",[("教材","markdown",lesson)],"02-B 股东能做什么：权利、义务与治理基础",image_png)
    make_pdf(out/"02-B-assessment.pdf",[("课后练习","markdown",assessment)],"02-B 课后练习与自检",image_png)
    make_pdf(out/"02-B-self-check-cards.pdf",[("自检卡","cards",cards_obj)],"02-B 六张学生自检卡",image_png)
    make_pdf(out/"02-B-complete-study-material.pdf",[("教材","markdown",lesson),("课后练习","markdown",assessment),("六张自检卡","cards",cards_obj)],"02-B 完整学习资料",image_png)
    readme=f"""# 02-B｜股东能做什么：权利、义务与治理基础

**版本：** v{VERSION}（G7静态构建候选）  
**状态：** 私有学生版候选；未发布、未合并、未标记 G7-released。  
**构建日期：** {BUILD_DATE}  
**法规与来源核对截止：** {SOURCE_CUTOFF}

## 学习入口
- [教材](index.html)
- [课后练习](assessment.html)
- [六张自检卡](self-check.html)
- 02-B-textbook.pdf：教材PDF
- 02-B-assessment.pdf：课后练习PDF
- 02-B-self-check-cards.pdf：自检卡PDF
- 02-B-complete-study-material.pdf：完整学习资料PDF

## 学习安排
- 正文课程建议约60分钟。
- 正式练习建议约15分钟。
- 六张自检卡约22分钟，属于课后补充，不计入60分钟。
- 时间为教学设计估计，尚未经过真实学员计时校准。

## 数据与版本
- 知识图谱快照：27个节点、45条关系边，其中37条 requires 边。
- 关联来源登记：34条（只保留来源元数据和官方链接，不包含内部claim ledger）。
- 原始教材、练习、卡片JSON保存在 source/；SVG原件保存在 assets/。
- 完整构建指纹和输入SHA见 BUILD-MANIFEST.json。

## 学生/教师隔离
- 本包仅包含学生教材、练习和自检卡。
- 不包含教师参考答案、评分密钥或私有rubric。
- 六张卡的 answer_ref 与 rubric_ref 均为空。
- 静态HTML无法强制实现“提交后才释放反馈”；自检标准默认折叠，真实提交与反馈门控仍需学习平台实现和测试。

## 来源与版权边界
- 课程正文与SVG为项目教材内容；SVG在构建时保持原件不变。
- 官方法规、交易所规则、公告和服务入口仅提供超链接及来源元数据，不将第三方文件复制进本包。
- 来源登记中的授权/许可状态尚未逐项取得明确授权结论；本候选包保持Private。任何公开分发前，须完成逐项许可核查或确认仅链接使用的适用条件。

## G7状态
本目录为G7静态构建候选，不代表发布批准。学生PR #82与教师PR #4保持Draft/Open；本候选未进入main、未公开部署、未创建release tag。
"""
    (out/"README.md").write_text(readme,encoding="utf-8")
    changelog=f"""# Changelog｜02-B

## v{VERSION} — {BUILD_DATE}（G7 build candidate）
- 基于G6冻结版本构建静态教材、练习、自检卡HTML。
- 生成四份ReportLab Platypus PDF。
- 生成27节点/45边知识图谱JSON与CSV快照、34条来源元数据登记。
- 保留原始SVG；生成PNG仅用于PDF嵌入。
- 加入学生侧答案隔离与静态反馈门控限制说明。
- 本版本是私有构建候选，不是已发布版本；没有修改课程正文、正式题目或自检卡内容。
"""
    (out/"CHANGELOG.md").write_text(changelog,encoding="utf-8")
    html_validation=validate_html(out); pdf_validation=validate_pdfs(out)
    forbidden=[p.name for p in out.rglob("*") if p.is_file() and any(k in p.name.lower() for k in ("rubric","answer-key","teacher-answer","instructor-vault"))]
    assert not forbidden,f"teacher-only filenames found: {forbidden}"
    packaged_cards=json.loads((out/"source/cards-02-B.json").read_text(encoding="utf-8"))
    assert all(c.get("answer_ref") is None and c.get("rubric_ref") is None for c in packaged_cards["cards"])
    graph=json.loads((out/"data/graph.json").read_text(encoding="utf-8"))
    assert set(graph.keys())=={"version","nodes","edges"} and len(graph["nodes"])==27 and len(graph["edges"])==45
    hashes={}
    for p in sorted(out.rglob("*")):
        if p.is_file() and p.name not in {"BUILD-MANIFEST.json","BUILD-HASHES.txt","02-B-网页学习包.zip"}:
            hashes[str(p.relative_to(out))]=sha256(p)
    manifest={
        "lesson_id":"02-B","version":VERSION,"build_date":BUILD_DATE,"status":"private-g7-build-candidate-not-released",
        "source_cutoff":SOURCE_CUTOFF,
        "g6":{"status":"G6-content-pass","score":98,"critical":0,"major":0,"minor":2,"review_blob_sha":G6_REVIEW_SHA},
        "source_git_blob_shas":SOURCE_GIT_BLOBS,"graph":graph_stats,"html":html_validation,"pdf":pdf_validation,
        "student_answer_isolation":{"cards":6,"answer_ref_null":True,"rubric_ref_null":True,"teacher_answer_files":0},
        "hashes_sha256":hashes,
        "known_limits":["静态HTML不具备提交后反馈门控执行能力","sources.csv原始license字段未确定；本包只链接官方来源、不再分发第三方文件","真实学员试学、计时、读屏器和移动真机测试未在本次构建中执行"]
    }
    (out/"BUILD-MANIFEST.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    zip_path=out/"02-B-网页学习包.zip"
    with zipfile.ZipFile(zip_path,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p in sorted(out.rglob("*")):
            if p.is_file() and p!=zip_path and p.name!="BUILD-HASHES.txt":z.write(p,arcname=str(p.relative_to(out)))
    with zipfile.ZipFile(zip_path) as z:assert z.testzip() is None
    (out/"BUILD-HASHES.txt").write_text("\n".join(["02-B G7 build hashes",f"version=v{VERSION}",f"zip_sha256={sha256(zip_path)}",f"manifest_sha256={sha256(out/'BUILD-MANIFEST.json')}",f"zip_bytes={zip_path.stat().st_size}"])+"\n",encoding="utf-8")
    print(json.dumps({"out":str(out),"graph":graph_stats,"html":html_validation,"pdf":pdf_validation,"zip_bytes":zip_path.stat().st_size,"zip_sha256":sha256(zip_path),"manifest_sha256":sha256(out/"BUILD-MANIFEST.json")},ensure_ascii=False,indent=2))

if __name__=="__main__":main()
