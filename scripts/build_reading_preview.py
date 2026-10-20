#!/usr/bin/env python3
"""Student-only HTML preview, using Python standard library. Not a release."""
import argparse,base64,html,json,re
from html.parser import HTMLParser
from pathlib import Path

FILES=[("lessons/unit-01/01-A.md","01-A.html"),("assessment/unit-01/01-A.md","01-A-exercises.html")]
SVG="figures/unit-01/01-A-funds.svg"
BAD=["reviews/","instructor-rubric","private-key/","answer_ref","common_mistake_tags","claim_mapping:","SRC-","C-01-A-"]
CSS="""*{box-sizing:border-box}body{margin:0;background:#f2f5f7;color:#28394a;font-family:"Microsoft YaHei","PingFang SC","Noto Sans CJK SC",sans-serif;font-size:16px;line-height:1.87}
.top{background:#183f59;color:white;padding:10px 22px;font-size:12px}.layout{display:grid;grid-template-columns:198px minmax(0,1fr);gap:24px;max-width:1120px;margin:24px auto;padding:0 18px}
aside{position:sticky;top:18px;align-self:start;max-height:95vh;overflow:auto;font-size:13px}aside strong{display:block;padding:10px;color:#194765}aside a{display:block;text-decoration:none;color:#4a6272;padding:7px 9px;border-left:2px solid transparent}
aside a:hover{border-color:#27799c;background:#e2edf2}.paper{background:white;border:1px solid #e3ecf0;border-radius:8px;padding:44px min(6vw,68px);min-width:0;box-shadow:0 8px 26px #17324812}
.kicker{border-bottom:1px solid #d8e4e9;color:#486778;font-size:12px;padding-bottom:12px;margin-bottom:22px}
h1,h2,h3{color:#183f59;line-height:1.45}h1{font-size:30px;margin:0 0 24px}h2{font-size:21px;margin:39px 0 14px;padding-bottom:9px;border-bottom:1px solid #d8e3e9}h3{font-size:17px;margin:26px 0 12px}
p{margin:0 0 15px;text-align:justify;overflow-wrap:anywhere}strong{color:#193d55}li{margin:0 0 6px}ul,ol{padding-left:1.55em;margin:0 0 17px}
blockquote{margin:17px 0 25px;padding:12px 16px;background:#eef5f7;border-left:3px solid #7d9fb1}blockquote p{margin:0}
hr{border:0;border-top:1px solid #d8e4e9;margin:30px 0}
.figure{margin:23px 0;text-align:center}.figure img{display:block;width:100%;height:auto;margin:auto}.figure figcaption{text-align:left;font-size:12px;color:#596f7f}
.tablewrap{max-width:100%;overflow-x:auto;margin:12px 0 22px}table{border-collapse:collapse;width:100%;font-size:13px;line-height:1.7}td,th{border:1px solid #d8e3e9;padding:8px;vertical-align:top}th{background:#ebf3f6;text-align:left}
a{color:#156c91;overflow-wrap:anywhere}.foot{border-top:1px solid #d8e3e9;margin-top:42px;padding-top:14px;color:#607180;font-size:12px}
@media(max-width:780px){body{font-size:15px}aside{position:static;max-height:none;padding:12px 15px;background:#edf3f6}aside a{display:inline-block;border:0;border-bottom:1px solid #bccfd8;margin-right:6px;padding:5px}.layout{display:block;margin:0;padding:0}.paper{border:0;box-shadow:none;border-radius:0;padding:22px 17px}h1{font-size:24px}h2{font-size:19px;margin-top:30px}h3{font-size:16px}}
@page{size:A4;margin:16mm 15mm 18mm}
@media print{body{background:white;font-size:10.5pt;line-height:1.67}.top,aside{display:none}.layout{display:block;margin:0;padding:0}.paper{box-shadow:none;border:0;padding:0}h1{font-size:21pt}h2{font-size:14.5pt;margin:20pt 0 9pt;break-after:avoid}h3{font-size:12pt;margin:13pt 0 7pt;break-after:avoid}p{margin-bottom:8pt}li{margin-bottom:3pt}p,li{orphans:3;widows:3}table,blockquote,.figure{break-inside:avoid}a{color:#194765;text-decoration:none}.figure img{max-height:158mm}th,td{padding:5pt}.foot{margin-top:25pt}}
"""

def inline(s):
    v=html.escape(s.strip(),quote=True)
    v=re.sub(r"\*\*([^*]+)\*\*",lambda m:"<strong>"+m.group(1)+"</strong>",v)
    def link(m):
        label,url=m.groups()
        return '<a href="'+html.escape(url,quote=True)+'" rel="noopener noreferrer">'+label+"</a>"
    return re.sub(r"\[([^\[\]]+)\]\((https?://[^ )]+)\)",link,v)

def convert(doc,uri):
    doc=re.sub(r"<!--.*?-->","",doc,flags=re.S)
    lines=doc.splitlines();i=0;out=[];sections=[];n=0
    while i<len(lines):
        t=lines[i].strip()
        if not t:i+=1;continue
        a=re.fullmatch(r'<a id="(node-K-01-A-\d{2})"></a>',t)
        if a:out.append('<div id="'+a.group(1)+'" class="node-anchor"></div>');i+=1;continue
        h=re.match(r"^(#{1,3})\s+(.+)",t)
        if h:
            level=len(h.group(1));n+=1;identifier="sec-"+str(n)
            out.append("<h"+str(level)+' id="'+identifier+'">'+inline(h.group(2))+"</h"+str(level)+">")
            if level==2:sections.append((identifier,h.group(2)))
            i+=1;continue
        if t=="---":out.append("<hr>");i+=1;continue
        im=re.fullmatch(r"!\[([^\]]+)\]\(([^)]+)\)",t)
        if im:
            if im.group(2)!="../../figures/unit-01/01-A-funds.svg":raise ValueError("Unapproved image path")
            out.append('<figure class="figure"><img alt="'+html.escape(im.group(1),quote=True)+'" src="'+uri+'"><figcaption>两项独立的存款与贷款合同关系（金额均为假设）</figcaption></figure>');i+=1;continue
        if t.startswith("|"):
            raw=[]
            while i<len(lines) and lines[i].strip().startswith("|"):
                raw.append([x.strip() for x in lines[i].strip().strip("|").split("|")]);i+=1
            if len(raw)>1 and all(re.fullmatch(r":?-{3,}:?",x) for x in raw[1]):
                out.append('<div class="tablewrap"><table><thead><tr>'+''.join('<th scope="col">'+inline(x)+"</th>" for x in raw[0])+'</tr></thead><tbody>')
                for row in raw[2:]:out.append("<tr>"+''.join("<td>"+inline(x)+"</td>" for x in row)+"</tr>")
                out.append("</tbody></table></div>")
            else:out.append("<p>"+inline(" ".join(" ".join(r) for r in raw))+"</p>")
            continue
        if t.startswith(">"):
            buf=[]
            while i<len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip().lstrip(">").strip());i+=1
            out.append("<blockquote><p>"+inline(" ".join(buf))+"</p></blockquote>");continue
        l=re.match(r"^([-*]|\d+\.)\s+(.+)",t)
        if l:
            tag="ol" if l.group(1).endswith(".") else "ul";items=[]
            while i<len(lines):
                x=re.match(r"^([-*]|\d+\.)\s+(.+)",lines[i].strip())
                if not x or ("ol" if x.group(1).endswith(".") else "ul")!=tag:break
                items.append(x.group(2));i+=1
            out.append("<"+tag+">"+''.join("<li>"+inline(x)+"</li>" for x in items)+"</"+tag+">");continue
        buf=[t];i+=1
        while i<len(lines):
            x=lines[i].strip()
            if not x or re.match(r"^(#{1,3})\s+|^[-*]\s+|^\d+\.\s+|^\||^>|^---$|^<a id=|^!\[",x):break
            buf.append(x);i+=1
        out.append("<p>"+inline(" ".join(buf))+"</p>")
    return "\n".join(out),sections

class Check(HTMLParser):
    def __init__(self):super().__init__();self.ids=[];self.images=[];self.hrefs=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if "id" in a:self.ids.append(a["id"])
        if tag=="img":self.images.append(a)
        if tag=="a":self.hrefs.append(a.get("href",""))

def main():
    p=argparse.ArgumentParser();p.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument("--out",type=Path);a=p.parse_args()
    root=a.root.resolve();output=(a.out or root/"previews").resolve();output.mkdir(parents=True,exist_ok=True)
    svg=(root/SVG).read_text(encoding="utf-8-sig")
    if "<svg" not in svg:raise ValueError("SVG missing")
    uri="data:image/svg+xml;base64,"+base64.b64encode(svg.encode("utf-8")).decode("ascii")
    index=[]
    for filename,outputname in FILES:
        md=(root/filename).read_text(encoding="utf-8-sig")
        body,headings=convert(md,uri)
        nav="".join('<a href="#'+key+'">'+html.escape(name)+"</a>" for key,name in headings)
        page='<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>01-A 金融体系为什么存在？ · 学生预览</title><style>'+CSS+'</style></head><body><div class="top">股票知识学习 · 01-A · 学生预览稿（尚未正式出版）</div><div class="layout"><aside aria-label="章节目录"><strong>章节导航</strong>'+nav+'</aside><main class="paper"><div class="kicker">01-A / 自主学习</div><article>'+body+'</article><div class="foot">本资料仅供内部阅读检查，暂不代表正式教材发布。</div></main></div></body></html>'
        for token in BAD:
            if token.lower() in page.lower():raise ValueError("Teacher/editor marker in student HTML: "+token)
        chk=Check();chk.feed(page)
        if len(chk.ids)!=len(set(chk.ids)):raise ValueError("Duplicate ids")
        if filename==FILES[0][0]:
            for id_ in ("node-K-01-A-01","node-K-01-A-02","node-K-01-A-03"):
                if chk.ids.count(id_)!=1:raise ValueError("Missing node id: "+id_)
            if len(chk.images)!=1 or not chk.images[0].get("alt"):raise ValueError("Image or alt missing")
            if not chk.images[0]["src"].startswith("data:image/svg+xml;base64,"):raise ValueError("Image not embedded")
        if not any(x.startswith("#sec-") for x in chk.hrefs):raise ValueError("Missing nav links")
        (output/outputname).write_text(page,encoding="utf-8")
        index.append({"name":outputname,"bytes":len(page.encode("utf-8")),"id_count":len(chk.ids),"image_count":len(chk.images)})
    result={"course":"01-A","status":"G6-preview-not-published","files":index,"student_only":True,"teacher_answers_included":False}
    (output/"manifest.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("OK: "+json.dumps(result,ensure_ascii=False))
if __name__=="__main__":main()
