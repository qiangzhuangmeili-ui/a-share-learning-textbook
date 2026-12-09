#!/usr/bin/env python3
"""Reproducible public student-release static package builder for lesson 02-C.

Run from the repository root:
  python tools/build_02C_static.py --root . --out finished-lessons/02-C

Dependencies: mistune, reportlab, beautifulsoup4, pypdf.
PDFs are built with ReportLab Platypus and the built-in STSong-Light CID font.
"""
from __future__ import annotations
import argparse, csv, hashlib, html, json, re, zipfile
from collections import defaultdict
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

import mistune
from bs4 import BeautifulSoup
from pypdf import PdfReader
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, ListFlowable, ListItem,
    LongTable, Table, TableStyle, HRFlowable, Preformatted, KeepTogether, Flowable
)

VERSION = "1.0.0"
BUILD_DATE = "2026-12-09"
SOURCE_CUTOFF = "2026-12-09"
G6_REVIEW_SHA = "715ccc562a5aca0f5de9c18a2a553dd0fc71a0e4"
SOURCE_GIT_BLOBS = {
    "lessons/unit-02/02-C.md": "78a735970fb9793818dbab968fe278d48ab176b3",
    "assessment/unit-02/02-C.md": "1b76ef468f6d76b9792264dcf46757b81526c554",
    "cards/unit-02/02-C.json": "e4c158d8343ea1f47e9ca5fdb2664d66e5607b79",
    "figures/unit-02/02-C-profit-cash-dividend.svg": "0bb1ba4b3f9f513099ae018e413bb4973cdefe73",
    "curriculum/nodes-01.csv": "ef484b9e63c20ba872b70686226ec64d7a78cdb2",
    "curriculum/nodes-02.csv": "c404c1a983edd931acb5450913955d261566c5d9",
    "curriculum/edges-01.csv": "6fdaab5bf4bffa77b0e42ed8049464a8a75f5832",
    "curriculum/edges-02.csv": "c6b724675f6fbefbc992e064948c2d57ebb41164",
    "sources/sources.csv": "b24376d005aa61897790740c724133b6413841e8",
    "sources/claim-ledgers/02-C.csv": "571a41e6ab30bcd686b33c672f1386e0e6a53880",
    "reviews/02-C-g6-independent-review.md": G6_REVIEW_SHA,
    "reviews/02-C-g6-minor-followup.md": "c976ec47865c3777b636394c103f310caa48d549",
    "reviews/02-C-editor-approval.md": "f7438b41e44373e93afa6f703a1f3ec8ce26562c"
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

class CJKDiagram(Flowable):
    """Vector diagram for PDF output; uses ReportLab's built-in STSong-Light CID font."""
    def __init__(self, width=500, height=326):
        super().__init__()
        self.width, self.height = width, height
    def draw(self):
        c=self.canv
        sx,sy=self.width/482.0,self.height/318.0
        X=lambda v:v*sx
        Y=lambda v:v*sy
        def box(x,y,w,h,lines,fill="#f8fafc",fs=8.0):
            c.setFillColor(colors.HexColor(fill));c.setStrokeColor(colors.HexColor("#475569"));c.setLineWidth(1)
            c.roundRect(X(x),Y(y),X(w),Y(h),6,stroke=1,fill=1)
            c.setFillColor(colors.HexColor("#172033"));c.setFont("STSong-Light",fs)
            start=Y(y+h/2)+(len(lines)-1)*fs*.58
            for i,line in enumerate(lines):c.drawCentredString(X(x+w/2),start-i*fs*1.25,line)
        def arrow(x1,y1,x2,y2,dashed=False,label=None,lx=None,ly=None):
            c.saveState()
            col=colors.HexColor("#64748b" if dashed else "#475569")
            c.setStrokeColor(col);c.setFillColor(col);c.setLineWidth(1.3)
            if dashed:c.setDash(4,3)
            c.line(X(x1),Y(y1),X(x2),Y(y2))
            import math
            a=math.atan2(Y(y2)-Y(y1),X(x2)-X(x1));sz=5
            p=c.beginPath();p.moveTo(X(x2),Y(y2))
            p.lineTo(X(x2)-sz*math.cos(a-.45),Y(y2)-sz*math.sin(a-.45))
            p.lineTo(X(x2)-sz*math.cos(a+.45),Y(y2)-sz*math.sin(a+.45));p.close()
            c.setDash();c.drawPath(p,stroke=0,fill=1)
            if label:
                c.setFont("STSong-Light",6.6);c.setFillColor(colors.HexColor("#334155"))
                c.drawCentredString(X(lx if lx is not None else (x1+x2)/2),Y(ly if ly is not None else (y1+y2)/2+5),label)
            c.restoreState()
        c.setFont("STSong-Light",10);c.setFillColor(colors.HexColor("#172033"))
        c.drawCentredString(self.width/2,Y(305),"利润、现金、可分配利润和分红不是同一个数字")
        box(0,245,145,48,["利润表：净利润","期间经营成果"])
        box(168,245,145,48,["经营活动现金流量净额","期间现金流量"],fs=7.7)
        box(337,245,145,48,["期末现金及现金等价物","期末时点余额"],fs=7.7)
        arrow(145,269,168,269,label="间接法",ly=281);arrow(313,269,337,269,True,label="汇总",ly=281)
        box(0,151,220,63,["可分配利润","法律与会计资料核对","亏损、公积金、章程、板块规则"],fs=7.8)
        box(255,151,227,63,["现金与未来资金安排","经营现金流、期末现金、投资支出","偿债、营运资金、融资安排"],fs=7.6)
        arrow(72,245,72,214,label="税后利润等",lx=100,ly=226)
        arrow(409,245,409,214,True,label="资金状况参考",lx=440,ly=226)
        arrow(220,151,220,132);arrow(368,151,368,132,True)
        c.setFont("STSong-Light",8.5);c.setFillColor(colors.HexColor("#172033"))
        c.drawCentredString(self.width/2,Y(124),"分红方案与公司治理程序")
        c.setStrokeColor(colors.HexColor("#475569"));c.roundRect(X(0),Y(62),X(482),Y(55),6,stroke=1,fill=0)
        box(10,76,140,26,["董事会拟定方案"],fill="#ffffff",fs=7.8)
        box(171,76,140,26,["股东会审议批准"],fill="#ffffff",fs=7.8)
        box(332,76,140,26,["董事会依法执行"],fill="#ffffff",fs=7.8)
        arrow(150,89,171,89);arrow(311,89,332,89)
        arrow(402,62,150,35);arrow(402,62,333,35)
        box(70,4,160,30,["现金分红","依法向股东分配现金"],fill="#ffffff",fs=7.6)
        box(253,4,160,30,["利润留存","未分配部分留在公司权益中"],fill="#ffffff",fs=7.2)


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
                        story.append(Paragraph("利润、现金、可分配利润与分红关系图（PDF矢量重绘；原始SVG随包保留）",styles["Small"]))
                        story.append(CJKDiagram(width=available_width*0.98,height=available_width*0.98*326/500))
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
    canvas.drawString(42,A4[1]-30,"02-C｜公司赚了钱，为什么不一定分红")
    canvas.drawRightString(A4[0]-42,24,f"学生版 v{VERSION}｜第 {doc.page} 页")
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
    assert len(ids)==len(set(ids)) and len(nodes)==30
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
    assert len(edges)==50 and req_count==39
    graph={"version":"02-C-v"+VERSION,"nodes":nodes,"edges":edges}
    (out/"data/graph.json").write_text(json.dumps(graph,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    for rel in ("curriculum/nodes-01.csv","curriculum/nodes-02.csv","curriculum/edges-01.csv","curriculum/edges-02.csv"):
        (out/"data"/Path(rel).name).write_bytes((root/rel).read_bytes())
    source_rows=read_csv(root/"sources/sources.csv")
    needed=set()
    for n in nodes:needed.update(filter(None,n.get("source_ids","").split(";")))
    selected=[r for r in source_rows if r["source_id"] in needed]
    found={r["source_id"] for r in selected}
    assert needed==found,f"unresolved source IDs: {sorted(needed-found)}"
    fields=["source_id","title","publisher","url","published_date","accessed_date","jurisdiction","locator","license","verification_status","remarks"]
    write_csv(out/"data/source-registry.csv",selected,fields)
    claim_rows=read_csv(root/"sources/claim-ledgers/02-C.csv")
    lesson_needed=set()
    for claim in claim_rows: lesson_needed.update(filter(None,claim.get("source_id","").split(";")))
    lesson_selected=[r for r in source_rows if r["source_id"] in lesson_needed]
    lesson_found={r["source_id"] for r in lesson_selected}
    assert lesson_needed==lesson_found,f"unresolved 02-C claim source IDs: {sorted(lesson_needed-lesson_found)}"
    assert len(lesson_selected)==20
    write_csv(out/"data/source-registry-02-C.csv",lesson_selected,fields)
    audit=root/"reviews/02-C-source-audit.md"
    if audit.exists(): (out/"SOURCE-AUDIT.md").write_bytes(audit.read_bytes())
    return {"nodes":len(nodes),"edges":len(edges),"requires_edges":req_count,"source_records":len(selected),"lesson_claim_source_records":len(lesson_selected)}

def build_html(root,out,cards_obj):
    md_html=mistune.create_markdown(plugins=["table"],escape=False)
    lesson=(root/"lessons/unit-02/02-C.md").read_text(encoding="utf-8")
    assessment=(root/"assessment/unit-02/02-C.md").read_text(encoding="utf-8")
    lesson=lesson.replace("../../figures/unit-02/02-C-profit-cash-dividend.svg","assets/02-C-profit-cash-dividend.svg")
    lesson=lesson.replace("../../assessment/unit-02/02-C.md","assessment.html")
    assessment=assessment.replace("../../lessons/unit-02/02-C.md","index.html")
    assessment=re.sub(r"<!--\s*assessment_id:\s*(Q-02-C-[0-9]{2})\s*-->",r'<a id="\1"></a>',assessment)
    lhtml=md_html(lesson); ahtml=md_html(assessment)
    lhtml=re.sub(r'<a href="(https?://[^"]+)"',r'<a href="\1" target="_blank" rel="noopener noreferrer"',lhtml)
    ahtml=re.sub(r'<a href="(https?://[^"]+)"',r'<a href="\1" target="_blank" rel="noopener noreferrer"',ahtml)
    nav='<header class="site-header"><div class="header-inner"><a class="brand" href="index.html">02-C｜公司盈利与现金分红</a><nav><a href="index.html">教材</a><a href="assessment.html">正式练习</a><a href="self-check.html">六张自检卡</a></nav></div></header>'
    footer=f'<footer>02-C 学生版 v{VERSION}｜法规与来源核对截至 {SOURCE_CUTOFF}</footer>'
    def page(title,body):
        return f"""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="index,follow"><meta name="description" content="A股学习课程02-C：公司盈利、现金流、可分配利润与现金分红"><title>{html.escape(title)}</title><link rel="stylesheet" href="styles.css"></head><body>{nav}<main><p class="kicker">A股学习课程｜02-C｜版本 v{VERSION}</p>{body}</main>{footer}</body></html>"""
    (out/"index.html").write_text(page("02-C 公司赚了钱，为什么不一定分红",lhtml),encoding="utf-8")
    (out/"assessment.html").write_text(page("02-C 正式练习",ahtml),encoding="utf-8")
    cards_html=[]
    for card in cards_obj["cards"]:
        criteria="".join(f"<li>{html.escape(x)}</li>" for x in card.get("pass_criteria",[]))
        errors="".join(f"<li>{html.escape(x)}</li>" for x in card.get("common_errors",[]))
        cards_html.append(f"""<section class="card" id="{html.escape(card["card_id"])}"><p class="card-meta">{html.escape(card["card_id"])}｜{html.escape(card["node_id"])}｜难度 {card["difficulty"]}｜预计 {card["estimated_minutes"]} 分钟</p><h2>{html.escape({"recall":"回忆卡","apply":"应用卡","compare":"比较卡","connect":"综合迁移卡"}.get(card["kind"],card["kind"]))}</h2><p class="card-front">{html.escape(card["front"])}</p><details><summary>查看提示</summary><p>{html.escape(card["hint"])}</p></details><details><summary>完成独立作答后展开自检标准</summary><ul>{criteria}</ul><p><b>常见错误</b></p><ul>{errors}</ul></details><p class="card-meta"><a href="index.html#node-{html.escape(card["node_id"])}">回到对应知识节点</a></p></section>""")
    card_body='<h1>02-C 六张学生自检卡</h1><div class="callout"><b>使用规则：</b>先独立作答，再展开自检标准。静态网页不能技术性强制提交后才显示反馈；本页不含教师参考答案或评分密钥，正式提交后反馈门控仍需由学习平台实现。</div>'+''.join(cards_html)
    (out/"self-check.html").write_text(page("02-C 六张学生自检卡",card_body),encoding="utf-8")
    (out/"styles.css").write_text(CSS.strip()+"\n",encoding="utf-8")
    (out/"assets").mkdir(parents=True,exist_ok=True)
    (out/"assets/02-C-profit-cash-dividend.svg").write_bytes((root/"figures/unit-02/02-C-profit-cash-dividend.svg").read_bytes())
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
    for a in ["node-K-02-C-01","node-K-02-C-02","node-K-02-C-03"]:
        if not soups["index.html"].find(id=a):errors.append("index missing "+a)
    for q in ["Q-02-C-01","Q-02-C-02","Q-02-C-03"]:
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
        assert "现金" in full or "自检卡" in full,f"PDF text extraction failed: {p.name}"
        assert "\ufffd" not in full,f"replacement char in {p.name}"
        results[p.name]={"pages":len(reader.pages),"text_pages":nonempty,"bytes":p.stat().st_size}
    assert len(results)==4,f"expected 4 PDFs, got {len(results)}"
    return results

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--root",default="."); ap.add_argument("--out",default="finished-lessons/02-C")
    args=ap.parse_args(); root=Path(args.root).resolve(); out=Path(args.out).resolve(); out.mkdir(parents=True,exist_ok=True)
    cards_obj=json.loads((root/"cards/unit-02/02-C.json").read_text(encoding="utf-8"))
    lesson=(root/"lessons/unit-02/02-C.md").read_text(encoding="utf-8")
    assessment=(root/"assessment/unit-02/02-C.md").read_text(encoding="utf-8")
    assert len(cards_obj["cards"])==6
    assert all(c.get("answer_ref") is None and c.get("rubric_ref") is None for c in cards_obj["cards"])
    assert all(q in assessment for q in ("Q-02-C-01","Q-02-C-02","Q-02-C-03"))
    source_dir=out/"source"; source_dir.mkdir(parents=True,exist_ok=True)
    for old_file in source_dir.iterdir():
        if old_file.is_file():old_file.unlink()
    source_map={"lessons/unit-02/02-C.md":"source/lesson-02-C.md","assessment/unit-02/02-C.md":"source/assessment-02-C.md","cards/unit-02/02-C.json":"source/cards-02-C.json"}
    for rel,dest_rel in source_map.items():
        dest=out/dest_rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes((root/rel).read_bytes())
    graph_stats=build_graph(root,out); html_stats=build_html(root,out,cards_obj)
    make_styles(); image_png=None
    make_pdf(out/"02-C-textbook.pdf",[("教材","markdown",lesson)],"02-C 公司赚了钱，为什么不一定分红",image_png)
    make_pdf(out/"02-C-assessment.pdf",[("课后练习","markdown",assessment)],"02-C 正式练习",image_png)
    make_pdf(out/"02-C-self-check-cards.pdf",[("自检卡","cards",cards_obj)],"02-C 六张学生自检卡",image_png)
    make_pdf(out/"02-C-complete-study-material.pdf",[("教材","markdown",lesson),("课后练习","markdown",assessment),("六张自检卡","cards",cards_obj)],"02-C 完整学习资料",image_png)
    readme=f"""# 02-C｜公司赚了钱，为什么不一定分红

**版本：** v{VERSION}（G7静态构建候选）  
**状态：** 学生版 v{VERSION} 公开发行候选；正式GitHub Release状态以tag及资产回读为准。  
**构建日期：** {BUILD_DATE}  
**法规与来源核对截止：** {SOURCE_CUTOFF}

## 学习入口
- [教材](index.html)
- [课后练习](assessment.html)
- [六张自检卡](self-check.html)
- 02-C-textbook.pdf：教材PDF
- 02-C-assessment.pdf：课后练习PDF
- 02-C-self-check-cards.pdf：自检卡PDF
- 02-C-complete-study-material.pdf：完整学习资料PDF

## 学习安排
- 正文课程建议约60分钟。
- 正式练习建议约15分钟。
- 六张自检卡约22分钟，属于课后补充，不计入60分钟。
- 时间为教学设计估计，尚未经过真实学员计时校准。

## 数据与版本
- 知识图谱快照：30个节点、50条关系边，其中39条 requires 边。
- 完整单元图谱来源登记：46条；本课claim ledger直接引用来源：20条（见 data/source-registry-02-C.csv）。
- 原始教材、练习、卡片JSON保存在 source/；SVG原件保存在 assets/。
- 完整构建指纹和输入SHA见 BUILD-MANIFEST.json。

## 学生/教师隔离
- 本包仅包含学生教材、练习和自检卡。
- 不包含教师参考答案、评分密钥或私有rubric。
- 六张卡的 answer_ref 与 rubric_ref 均为空。
- 静态HTML无法强制实现“提交后才释放反馈”；自检标准默认折叠，真实提交与反馈门控仍需学习平台实现和测试。

## 来源与版权边界
- 官方法规、交易所规则、公告和服务入口仅提供超链接、必要事实性引注及来源元数据，不将第三方原文、PDF、图片、图表或附件复制进本包。
- 本课20条claim ledger来源已完成逐项使用范围审计；未取得转载许可，不主张第三方作品授权。详见 SOURCE-AUDIT.md。
- 完整单元图谱来源登记46条；本课直接引用来源20条，分别见 data/source-registry.csv 与 data/source-registry-02-C.csv。

## G7状态
本目录为学生版 v{VERSION} 公开发行候选。学生PR #86待完成合并与Release资产归档；教师PR #5及教师仓库继续Private。静态HTML本身不等于已部署网站。
"""
    (out/"README.md").write_text(readme,encoding="utf-8")
    changelog=f"""# Changelog｜02-C

## v{VERSION} — {BUILD_DATE}（public student release candidate）
- 基于G6冻结版本构建静态教材、练习、自检卡HTML。
- 生成四份ReportLab Platypus PDF。
- 生成30节点/50边知识图谱JSON与CSV快照、46条来源元数据登记。
- 保留原始SVG；PDF中的图示由ReportLab使用STSong-Light CID字体矢量重绘，避免CairoSVG缺少CJK字体导致乱码。
- 加入学生侧答案隔离与静态反馈门控限制说明。
- 完成20条claim ledger来源的使用范围审计；将北交所规则改为稳定官方PDF链接；更新CAS31官方目录交叉核验记录。课程正文、正式题目和自检卡的教学内容未作实质修改。
"""
    (out/"CHANGELOG.md").write_text(changelog,encoding="utf-8")
    html_validation=validate_html(out); pdf_validation=validate_pdfs(out)
    forbidden=[p.name for p in out.rglob("*") if p.is_file() and any(k in p.name.lower() for k in ("rubric","answer-key","teacher-answer","instructor-vault"))]
    assert not forbidden,f"teacher-only filenames found: {forbidden}"
    packaged_cards=json.loads((out/"source/cards-02-C.json").read_text(encoding="utf-8"))
    assert all(c.get("answer_ref") is None and c.get("rubric_ref") is None for c in packaged_cards["cards"])
    graph=json.loads((out/"data/graph.json").read_text(encoding="utf-8"))
    assert set(graph.keys())=={"version","nodes","edges"} and len(graph["nodes"])==30 and len(graph["edges"])==50
    hashes={}
    for p in sorted(out.rglob("*")):
        if p.is_file() and p.name not in {"BUILD-MANIFEST.json","BUILD-HASHES.txt","02-C-网页学习包.zip"}:
            hashes[str(p.relative_to(out))]=sha256(p)
    manifest={
        "lesson_id":"02-C","version":VERSION,"build_date":BUILD_DATE,"status":"public-student-release-candidate",
        "source_cutoff":SOURCE_CUTOFF,
        "editor_approved":True,
        "g6":{"status":"G6-content-pass","score":92,"critical":0,"major":0,"minor":7,"review_blob_sha":G6_REVIEW_SHA,
              "minor_followup_blob_sha":"c976ec47865c3777b636394c103f310caa48d549",
              "owner_approval_blob_sha":"f7438b41e44373e93afa6f703a1f3ec8ce26562c"},
        "source_git_blob_shas":SOURCE_GIT_BLOBS,"graph":graph_stats,"html":html_validation,"pdf":pdf_validation,
        "student_answer_isolation":{"cards":6,"answer_ref_null":True,"rubric_ref_null":True,"teacher_answer_files":0},\n        "source_reuse_audit":{"claim_ledger_source_records":20,"third_party_source_files_reproduced":0,"third_party_images_or_figures_reproduced":0,"reuse_permission_claimed":False,"method":"original educational prose, necessary factual references and source hyperlinks only"},\n        "owner_release_authorized":True,
        "hashes_sha256":hashes,
        "known_limits":["静态HTML不具备提交后反馈门控执行能力","完整图谱46条来源登记含其他课程来源；02-C本课20条claim ledger来源已完成使用范围审计，未复制第三方作品","SRC-BSE-03旧HTML索引页有重定向问题，已替换为北交所官方稳定PDF链接","SRC-MOF-01旧目录页本次网页抓取未成功；财政部官方目录及2026版CAS30第3条交叉核验仍列示CAS31，未发现官方废止公告","真实学员试学、计时、读屏器和移动真机测试未在本次构建中执行","本项目不配置、不运行CI/GitHub Actions或自动化程序测试"]
    }
    (out/"BUILD-MANIFEST.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    zip_path=out/"02-C-网页学习包.zip"
    with zipfile.ZipFile(zip_path,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p in sorted(out.rglob("*")):
            if p.is_file() and p!=zip_path and p.name!="BUILD-HASHES.txt":z.write(p,arcname=str(p.relative_to(out)))
    with zipfile.ZipFile(zip_path) as z:assert z.testzip() is None
    (out/"BUILD-HASHES.txt").write_text("\n".join(["02-C G7 build hashes",f"version=v{VERSION}",f"zip_sha256={sha256(zip_path)}",f"manifest_sha256={sha256(out/'BUILD-MANIFEST.json')}",f"zip_bytes={zip_path.stat().st_size}"])+"\n",encoding="utf-8")
    print(json.dumps({"out":str(out),"graph":graph_stats,"html":html_validation,"pdf":pdf_validation,"zip_bytes":zip_path.stat().st_size,"zip_sha256":sha256(zip_path),"manifest_sha256":sha256(out/"BUILD-MANIFEST.json")},ensure_ascii=False,indent=2))

if __name__=="__main__":main()
