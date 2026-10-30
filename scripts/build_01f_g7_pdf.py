#!/usr/bin/env python3
"""Build 01-F student PDFs using ReportLab Platypus."""
from pathlib import Path
import argparse,hashlib,html,json,re
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as pdfcanvas
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak,Table,TableStyle,Flowable,KeepTogether,HRFlowable
FONT_PATH=Path("/usr/share/fonts/truetype/arphic-gbsn00lp/gbsn00lp.ttf")
if not FONT_PATH.exists():
 raise RuntimeError("Embedded Chinese font missing. Install fonts-arphic-gbsn00lp before building PDFs.")
FONT="ARPLSungtiLGB";pdfmetrics.registerFont(TTFont(FONT,str(FONT_PATH)));PAGE_W,PAGE_H=A4;LEFT=RIGHT=18*mm;TOP=17*mm;BOTTOM=17*mm;WIDTH=PAGE_W-LEFT-RIGHT
class DeterministicCanvas(pdfcanvas.Canvas):
 def __init__(self,*args,**kwargs):
  kwargs["invariant"]=1
  super().__init__(*args,**kwargs)
def inline_md(s):
 s=re.sub(r'<a\s+id=["\'][^"\']+["\']\s*>\s*</a>','',s);s=html.escape(s,quote=False);s=re.sub(r'https?://[^\s]+',lambda m:'<link href="'+html.escape(m.group(0),quote=True)+'" color="#235a84">官方原文链接</link>',s);s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s);s=re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)',r'<i>\1</i>',s);bt=chr(96);s=re.sub(re.escape(bt)+r'([^'+re.escape(bt)+r']+)'+re.escape(bt),r'<font color="#555555">\1</font>',s);return s
class DiagramFlowable(Flowable):
 def __init__(self,width=WIDTH,height=290):super().__init__();self.width,self.height=width,height
 def box(self,c,x,y,w,h,label):
  c.setFillColor(colors.HexColor("#F5F7FA"));c.setStrokeColor(colors.HexColor("#AAB4C0"));c.roundRect(x,y,w,h,5,stroke=1,fill=1);c.setFillColor(colors.HexColor("#182230"));c.setFont(FONT,8.5);c.drawCentredString(x+w/2,y+h/2-3,label)
 def line(self,c,x1,y1,x2,y2,color,dashed=False,arrow=False):
  c.saveState();c.setStrokeColor(colors.HexColor(color));c.setLineWidth(1.6)
  if dashed:c.setDash(3,2)
  c.line(x1,y1,x2,y2)
  if arrow:
   import math
   a=math.atan2(y2-y1,x2-x1);z=6;p=c.beginPath();p.moveTo(x2,y2);p.lineTo(x2-z*math.cos(a-.45),y2-z*math.sin(a-.45));p.lineTo(x2-z*math.cos(a+.45),y2-z*math.sin(a+.45));p.close();c.setFillColor(colors.HexColor(color));c.drawPath(p,stroke=0,fill=1)
  c.restoreState()
 def draw(self):
  c=self.canv;gap=10;panel=(self.width-gap)/2;c.setFont(FONT,11);c.setFillColor(colors.HexColor("#182230"));c.drawCentredString(self.width/2,self.height-14,"资金关系与股票登记变化（概念示意）")
  for x in (0,panel+gap):c.setFillColor(colors.white);c.setStrokeColor(colors.HexColor("#D0D7E0"));c.roundRect(x,8,panel,self.height-30,7,stroke=1,fill=1)
  c.setFont(FONT,9);c.drawCentredString(panel/2,self.height-38,"典型新股发行");c.drawCentredString(panel+gap+panel/2,self.height-38,"普通二级市场交易");bw=(panel-30)/2;lx=10;rx=panel+gap+10
  self.box(c,lx,self.height-105,bw,36,"发行人 / 公司");self.box(c,lx+bw+10,self.height-105,bw,36,"认购投资者");self.line(c,lx+bw,self.height-87,lx+bw+10,self.height-87,"#287A52");c.setFont(FONT,7);c.setFillColor(colors.HexColor("#287A52"));c.drawCentredString(panel/2,self.height-63,"认购价款 / 发行筹资（经济关系）");self.box(c,lx+panel/2-54,self.height-190,108,38,"证券登记结算机构");self.line(c,lx+panel/2+25,self.height-153,lx+bw+10,self.height-107,"#275D9F",arrow=True);c.setFillColor(colors.HexColor("#275D9F"));c.drawCentredString(panel/2+16,self.height-132,"初始登记结果");self.line(c,lx+bw/2,self.height-105,lx+panel/2-25,self.height-153,"#6B7280",dashed=True);c.setFillColor(colors.HexColor("#6B7280"));c.drawCentredString(panel/2,self.height-211,"发行 / 登记申报与服务（虚线）")
  self.box(c,rx,self.height-105,bw,36,"卖方投资者");self.box(c,rx+bw+10,self.height-105,bw,36,"买方投资者");self.line(c,rx+bw,self.height-82,rx+bw+10,self.height-82,"#287A52");c.setFillColor(colors.HexColor("#287A52"));c.drawCentredString(panel+gap+panel/2,self.height-63,"交易价款 / 卖出所得（经济关系）");self.line(c,rx+bw,self.height-98,rx+bw+10,self.height-98,"#275D9F",arrow=True);c.setFillColor(colors.HexColor("#275D9F"));c.drawCentredString(panel+gap+panel/2,self.height-118,"股票由卖方转让给买方");self.box(c,rx+panel/2-54,self.height-190,108,38,"证券登记结算机构");self.line(c,rx+bw/2,self.height-105,rx+panel/2-25,self.height-153,"#6B7280",dashed=True);self.line(c,rx+bw+10,self.height-105,rx+panel/2+25,self.height-153,"#6B7280",dashed=True);c.setFillColor(colors.white);c.rect(panel/2+16-43,self.height-137,86,15,stroke=0,fill=1);c.setFillColor(colors.HexColor("#275D9F"));c.drawCentredString(panel/2+16,self.height-132,"初始登记结果");c.setFillColor(colors.white);c.rect(panel+gap+panel/2-68,self.height-123,136,15,stroke=0,fill=1);c.setFillColor(colors.HexColor("#275D9F"));c.drawCentredString(panel+gap+panel/2,self.height-118,"股票由卖方转让给买方");c.setFillColor(colors.HexColor("#6B7280"));c.drawCentredString(panel+gap+panel/2,self.height-211,"交易 / 登记服务与交收安排（虚线）");c.setFont(FONT,7.2);c.setFillColor(colors.HexColor("#364152"));c.drawString(3,38,"绿色线＝资金经济关系；蓝色箭头＝股票/登记变化；灰色虚线＝申报/服务。");c.drawString(3,28,"范围：不表示个人账户直接划转，也不展开费用、账户路径或交收时点。")
def styles():
 return {"h1":ParagraphStyle("h1",fontName=FONT,fontSize=19,leading=27,spaceAfter=12,keepWithNext=True),"h2":ParagraphStyle("h2",fontName=FONT,fontSize=15,leading=21,textColor=colors.HexColor("#234f75"),spaceBefore=12,spaceAfter=7,keepWithNext=True),"h3":ParagraphStyle("h3",fontName=FONT,fontSize=12,leading=17,textColor=colors.HexColor("#234f75"),spaceBefore=8,spaceAfter=5,keepWithNext=True),"body":ParagraphStyle("body",fontName=FONT,fontSize=10.5,leading=16,spaceAfter=7,wordWrap="CJK"),"small":ParagraphStyle("small",fontName=FONT,fontSize=8.5,leading=12,spaceAfter=5,wordWrap="CJK"),"bullet":ParagraphStyle("bullet",fontName=FONT,fontSize=10.2,leading=15,leftIndent=12,firstLineIndent=-10,spaceAfter=4,wordWrap="CJK"),"table":ParagraphStyle("table",fontName=FONT,fontSize=8.4,leading=12,wordWrap="CJK"),"tablehead":ParagraphStyle("tablehead",fontName=FONT,fontSize=8.5,leading=12,wordWrap="CJK"),"card":ParagraphStyle("card",fontName=FONT,fontSize=10.2,leading=15,spaceAfter=5,wordWrap="CJK")}
def parse_md(md,diagram=True):
 st=styles();L=md.splitlines();out=[];i=0;p=[]
 def flush():
  nonlocal p
  if p:
   t=" ".join(x.strip() for x in p).strip()
   if t:out.append(Paragraph(inline_md(t),st["body"]))
   p=[]
 while i<len(L):
  line=L[i].rstrip();t=line.strip()
  if not t or t.startswith("<!--"):flush();i+=1;continue
  if t.startswith("<a id="):i+=1;continue
  if t.startswith("|"):
   flush();rows=[]
   while i<len(L) and L[i].lstrip().startswith("|"):
    r=[x.strip() for x in L[i].strip().strip("|").split("|")]
    if not all(re.fullmatch(r":?-{3,}:?",x.replace(" ","")) for x in r):rows.append(r)
    i+=1
   if rows:
    n=max(len(r) for r in rows);data=[]
    for ri,r in enumerate(rows):
     r=r+[""]*(n-len(r));data.append([Paragraph(inline_md(x),st["tablehead"] if ri==0 else st["table"]) for x in r])
    tb=Table(data,colWidths=[WIDTH/n]*n,repeatRows=1);tb.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#E9EEF4")),("GRID",(0,0),(-1,-1),.45,colors.HexColor("#C6CFD9")),("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),5),("RIGHTPADDING",(0,0),(-1,-1),5),("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5)]));out.extend([Spacer(1,4),tb,Spacer(1,8)])
   continue
  m=re.match(r'^!\[([^\]]*)\]\(([^)]+)\)$',t)
  if m:
   flush();out.append(Paragraph("图示："+html.escape(m.group(1))+"。PDF内附概念性矢量重绘；HTML版使用原始SVG。",st["small"]))
   if diagram:out.extend([DiagramFlowable(),Spacer(1,8)])
   i+=1;continue
  m=re.match(r'^(#{1,4})\s+(.*)$',line)
  if m:flush();n=len(m.group(1));out.append(Paragraph(inline_md(m.group(2)),st["h1"] if n==1 else st["h2"] if n==2 else st["h3"]));i+=1;continue
  if re.match(r'^\s*[-*]\s+',line):
   flush()
   while i<len(L) and re.match(r'^\s*[-*]\s+',L[i]):out.append(Paragraph("- "+inline_md(re.sub(r'^\s*[-*]\s+','',L[i]).strip()),st["bullet"]));i+=1
   continue
  if re.match(r'^\s*\d+\.\s+',line):
   flush()
   while i<len(L) and re.match(r'^\s*\d+\.\s+',L[i]):
    mnum=re.match(r'^\s*(\d+)\.\s+',L[i]);item=re.sub(r'^\s*\d+\.\s+','',L[i]).strip()
    out.append(Paragraph(mnum.group(1)+'. '+inline_md(item),st['bullet']));i+=1
   continue
  p.append(line);i+=1
 flush();return out
def parse_cards(cards):
 st=styles();out=[Paragraph("01-F 学生自检卡",st["h1"]),Paragraph("以下卡片不含答案或评分密钥。先独立作答，再根据提示回看教材。",st["body"])]
 for i,c in enumerate(cards.get("cards",[]),1):out.append(KeepTogether([Paragraph("自检卡 %d｜预计 %s 分钟"%(i,c.get("estimated_minutes","—")),st["h3"]),Paragraph("<b>任务：</b>"+html.escape(c.get("front","")),st["card"]),Paragraph("<b>提示：</b>"+html.escape(c.get("hint","")),st["card"]),Paragraph("<b>完成后自查：</b>"+html.escape(c.get("feedback_strategy","")),st["small"]),HRFlowable(width="100%",thickness=.45,color=colors.HexColor("#D0D7E0"),spaceBefore=4,spaceAfter=8)]))
 return out
def page(c,d):
 c.saveState();c.setFillColor(colors.HexColor("#5B6572"));c.setFont(FONT,8);c.drawString(LEFT,PAGE_H-10*mm,"股票知识学习｜01-F 一级市场与二级市场");c.setStrokeColor(colors.HexColor("#D7DDE5"));c.line(LEFT,PAGE_H-12*mm,PAGE_W-RIGHT,PAGE_H-12*mm);c.line(LEFT,12*mm,PAGE_W-RIGHT,12*mm);c.drawRightString(PAGE_W-RIGHT,7*mm,"学生版 · 第 %s 页"%d.page);c.restoreState()
def build(path,story,title):
 d=SimpleDocTemplate(str(path),pagesize=A4,rightMargin=RIGHT,leftMargin=LEFT,topMargin=TOP+5*mm,bottomMargin=BOTTOM+3*mm,title=title,author="股票知识学习");d.build(story,onFirstPage=page,onLaterPages=page,canvasmaker=DeterministicCanvas);b=path.read_bytes();return {"file":path.name,"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest(),"pages":len(re.findall(rb"/Type\s*/Page\b",b))}
def main():
 a=argparse.ArgumentParser();a.add_argument("--root",required=True);a.add_argument("--out",required=True);x=a.parse_args();r=Path(x.root);o=Path(x.out);o.mkdir(parents=True,exist_ok=True);lesson=(r/"lessons/unit-01/01-F.md").read_text(encoding="utf-8");ex=(r/"assessment/unit-01/01-F.md").read_text(encoding="utf-8");cards=json.loads((r/"cards/unit-01/01-F.json").read_text(encoding="utf-8"));res=[build(o/"01-F-教材.pdf",parse_md(lesson,True),"01-F 教材"),build(o/"01-F-课后练习.pdf",parse_md(ex,False),"01-F 课后练习"),build(o/"01-F-自检卡.pdf",parse_cards(cards),"01-F 学生自检卡")];combined=[Paragraph("01-F 完整学习材料",styles()["h1"]),Paragraph("教材、独立练习与学生自检卡合订版。学生版不含教师答案或评分密钥。",styles()["body"])]+parse_md(lesson,True)+[PageBreak(),Paragraph("课后练习",styles()["h1"])]+parse_md(ex,False)+[PageBreak()]+parse_cards(cards);res.append(build(o/"01-F-完整学习材料.pdf",combined,"01-F 完整学习材料"))
 source_paths={"lessons/unit-01/01-F.md":r/"lessons/unit-01/01-F.md","assessment/unit-01/01-F.md":r/"assessment/unit-01/01-F.md","cards/unit-01/01-F.json":r/"cards/unit-01/01-F.json"}
 fingerprints={}
 for name,path in source_paths.items():
  data=path.read_bytes()
  fingerprints[name]=hashlib.sha1(("blob %d\0"%len(data)).encode()+data).hexdigest()
 manifest={"lesson_id":"01-F","build_stage":"G7 candidate","builder":"scripts/build_01f_g7_pdf.py","renderer":"ReportLab Platypus","cjk_font":"AR PL SungtiL GB embedded TrueType subset","font_embedding":"embedded; does not depend on viewer-installed CJK fonts","base_commit":"6984dbd011cf6796c3cb221844bea21254583dba","source_fingerprints":fingerprints,"outputs":res,"answer_isolation":"Student PDFs contain no teacher answer key or scoring rubric; disclaimer-only matches are not treated as leaks.","diagram_note":"PDF contains a simplified vector redraw; arrows show initial-registration result to holder and share transfer from seller to buyer.","release_status":"candidate-not-released"}
 (o/"pdf-build-manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 print(json.dumps(manifest,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
