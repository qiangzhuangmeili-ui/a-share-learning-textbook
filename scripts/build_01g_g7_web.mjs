#!/usr/bin/env node
// Deterministic 01-G G7 student HTML + offline ZIP candidate builder.
// Node.js built-ins only. This script does not publish, merge, or create a Release.
import fs from 'node:fs/promises';
import path from 'node:path';
import crypto from 'node:crypto';

const root = path.resolve(process.argv[2] || process.cwd());
const out = path.resolve(process.argv[3] || path.join(root, 'build-candidates/01-G-g7-20261116'));
const buildDate = process.argv[4] || '2026-11-16';
const INPUT = {
  lesson: 'lessons/unit-01/01-G.md',
  assessment: 'assessment/unit-01/01-G.md',
  cards: 'cards/unit-01/01-G.json',
  svg1: 'lessons/unit-01/assets/01-G-financing-relations.svg',
  svg2: 'lessons/unit-01/assets/01-G-market-roles.svg',
  nodes: 'curriculum/nodes-01.csv',
  edges: 'curriculum/edges-01.csv',
  lessonMap: 'curriculum/lesson-map-01.csv',
  sources: 'sources/sources.csv',
  ledger: 'sources/claim-ledgers/01-G.csv'
};
const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&#39;');

function inline(s) {
  let links = [];
  s = String(s).replace(/\[([^\]]+)\]\(([^)]+)\)/g, (m,label,url) => {
    const safe = /^(https?:\/\/|mailto:|#|assets\/|教材\.html|课后练习\.html|self-check\.html)/i.test(url);
    if (!safe) return esc(label);
    const ext = /^https?:\/\//i.test(url);
    const tag = '<a href="' + esc(url) + '"' + (ext ? ' target="_blank" rel="noopener noreferrer"' : '') + '>' + esc(label) + '</a>';
    const token = '@@LINK' + links.length + '@@';
    links.push(tag); return token;
  });
  s = esc(s)
    .replace(/\*\*(.+?)\*\*/g,'<strong>$1</strong>')
    .replace(/~~(.+?)~~/g,'<del>$1</del>')
    .replace(/(?<!\*)\*([^*]+)\*(?!\*)/g,'<em>$1</em>')
    .replace(/\[(\d+(?:[,\-–]\d+)*)\]/g,'<sup>[$1]</sup>');
  for (let i=0;i<links.length;i++) s = s.replace('@@LINK'+i+'@@', links[i]);
  return s;
}
function render(md) {
  const lines = md.replace(/\r/g,'').split('\n');
  let out = '', i = 0, para = [];
  const flush = () => { if (para.length) { out += '<p>' + inline(para.join(' ')) + '</p>\n'; para = []; } };
  while (i < lines.length) {
    const raw = lines[i], t = raw.trim();
    if (!t) { flush(); i++; continue; }
    let m = t.match(/^<!--\s*assessment_id:\s*([A-Za-z0-9_-]+)\s*-->$/);
    if (m) { flush(); out += '<span id="' + esc(m[1]) + '" class="anchor"></span>\n'; i++; continue; }
    if (t.startsWith('<!--')) { flush(); i++; continue; }
    m = t.match(/^<a\s+id=["']([A-Za-z0-9_-]+)["']\s*><\/a>$/i);
    if (m) { flush(); out += '<span id="' + esc(m[1]) + '" class="anchor"></span>\n'; i++; continue; }
    m = t.match(/^!\[([^\]]*)\]\(([^)]+)\)$/);
    if (m) { flush(); out += '<figure><img loading="lazy" src="' + esc(m[2]) + '" alt="' + esc(m[1]) + '"><figcaption>' + esc(m[1]) + '</figcaption></figure>\n'; i++; continue; }
    m = raw.match(/^(#{1,4})\s+(.*)$/);
    if (m) {
      flush(); const n = m[1].length, tag = n + 1, text = m[2], q = text.match(/Q-01-G-0[123]/);
      const id = q ? q[0] : 'section-' + (i+1);
      out += '<h' + tag + ' id="' + id + '">' + inline(text) + '</h' + tag + '>\n'; i++; continue;
    }
    if (t === '---' || t === '***') { flush(); out += '<hr>\n'; i++; continue; }
    if (t.startsWith('|')) {
      flush(); const rows = [];
      while (i < lines.length && lines[i].trim().startsWith('|')) {
        const row = lines[i++].trim().replace(/^\|/,'').replace(/\|$/,'').split('|').map(x=>x.trim());
        if (!row.every(c=>/^:?-{3,}:?$/.test(c.replace(/\s/g,'')))) rows.push(row);
      }
      if (rows.length) {
        const n = Math.max.apply(null, rows.map(r=>r.length));
        out += '<div class="table-wrap"><table><thead><tr>';
        for (let j=0;j<n;j++) out += '<th>' + inline(rows[0][j] || '') + '</th>';
        out += '</tr></thead><tbody>';
        for (const row of rows.slice(1)) { out += '<tr>'; for (let j=0;j<n;j++) out += '<td>' + inline(row[j] || '') + '</td>'; out += '</tr>'; }
        out += '</tbody></table></div>\n';
      } continue;
    }
    if (/^[-*]\s+/.test(t)) {
      flush(); out += '<ul>';
      while (i < lines.length && /^\s*[-*]\s+/.test(lines[i])) {
        const item = lines[i++].trim().replace(/^[-*]\s+/,'');
        const cb = item.match(/^\[([ xX])\]\s*(.*)$/);
        out += cb ? '<li class="task"><input type="checkbox" disabled ' + (cb[1].toLowerCase()==='x'?'checked':'') + '> ' + inline(cb[2]) + '</li>' : '<li>' + inline(item) + '</li>';
      }
      out += '</ul>\n'; continue;
    }
    if (/^\d+\.\s+/.test(t)) {
      flush(); out += '<ol>';
      while (i < lines.length && /^\s*\d+\.\s+/.test(lines[i])) out += '<li>' + inline(lines[i++].trim().replace(/^\d+\.\s+/,'')) + '</li>';
      out += '</ol>\n'; continue;
    }
    para.push(t); i++;
  }
  flush(); return out;
}
const css = '*{box-sizing:border-box}body{margin:0;background:#f3f6f9;color:#1d2935;font:16px/1.78 -apple-system,BlinkMacSystemFont,"Noto Sans CJK SC","Microsoft YaHei",sans-serif}header{background:#173a57;color:#fff;padding:28px max(20px,calc((100vw - 960px)/2)) 24px}header h1{font-size:28px;line-height:1.35}nav{max-width:1000px;margin:18px auto;padding:0 20px;display:flex;gap:10px;flex-wrap:wrap}nav a{background:#fff;border:1px solid #d7e0e8;border-radius:9px;padding:7px 12px;text-decoration:none;color:#245b85}main{max-width:1000px;margin:0 auto 28px;padding:30px clamp(18px,4vw,42px);background:#fff;border:1px solid #dce3ea;border-radius:14px}h1,h2,h3,h4,h5{line-height:1.4;color:#183a55;overflow-wrap:anywhere}p,li,td{overflow-wrap:anywhere}h2{margin-top:32px;padding-bottom:8px;border-bottom:1px solid #dce3ea}h3{margin-top:24px}h4{margin-top:18px}h5{margin-top:14px}a{color:#1e5d91;overflow-wrap:anywhere}figure{text-align:center;margin:24px auto}figure img{max-width:100%;height:auto;border:1px solid #dce3ea;border-radius:8px}figcaption,footer{font-size:13px;color:#637181}.table-wrap{overflow-x:auto;margin:16px 0}table{border-collapse:collapse;width:100%;font-size:14px}th,td{border:1px solid #d3dce5;padding:9px 10px;text-align:left;vertical-align:top}th{background:#edf2f6}li{margin:5px 0}code{background:#f1f4f7;padding:1px 4px;border-radius:4px}blockquote{margin:18px 0;padding:12px 18px;border-left:4px solid #91a9bd;background:#f5f8fb}.card,.status{border:1px solid #d8e1e9;border-radius:12px;padding:18px;margin:16px 0}.hint{background:#f3f7fa;border-left:4px solid #92aabe;padding:10px 14px}.anchor{display:block;visibility:hidden}@media(max-width:600px){main{border-radius:0;border-left:0;border-right:0;padding:22px 16px}}@media print{body{background:#fff}header{background:#fff;color:#111}nav,footer{display:none}main{border:0;margin:0;padding:0}figure,table,.card{break-inside:avoid}}';
function page(title, subtitle, body) {
  return '<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><meta http-equiv="Content-Security-Policy" content="default-src \'self\'; img-src \'self\' file: data:; style-src \'unsafe-inline\'; script-src \'none\'; object-src \'none\'; base-uri \'none\'; form-action \'none\'"><title>' + esc(title) + '</title><style>' + css + '</style></head><body><header><small>股票知识学习 · 第一单元</small><h1>' + esc(title) + '</h1><p>' + esc(subtitle) + '</p></header><nav><a href="index.html">学习包首页</a><a href="教材.html">教材</a><a href="课后练习.html">课后练习</a><a href="self-check.html">自检卡</a></nav><main>' + body + '</main><footer>01-G学生学习材料候选版 · G6内容审查通过 · G7候选，尚未发行 · 不含教师答案</footer></body></html>';
}
function gitBlobSha(buf) { return crypto.createHash('sha1').update('blob ' + buf.length + '\0').update(buf).digest('hex'); }
function crc32(buf) { let c=0xffffffff; for (const b of buf) { c^=b; for(let k=0;k<8;k++) c=(c>>>1)^((c&1)?0xedb88320:0); } return (c^0xffffffff)>>>0; }
function zipStore(files) {
  const locals=[], centrals=[]; let offset=0;
  for (const [name,data] of Object.entries(files)) {
    const nb=Buffer.from(name,'utf8'), crc=crc32(data), l=Buffer.alloc(30+nb.length);
    l.writeUInt32LE(0x04034b50,0); l.writeUInt16LE(20,4); l.writeUInt16LE(0x0800,6); l.writeUInt16LE(0,8); l.writeUInt16LE(0,10); l.writeUInt16LE(0x21,12);
    l.writeUInt32LE(crc,14); l.writeUInt32LE(data.length,18); l.writeUInt32LE(data.length,22); l.writeUInt16LE(nb.length,26); l.writeUInt16LE(0,28); nb.copy(l,30);
    locals.push(l,data);
    const c=Buffer.alloc(46+nb.length); c.writeUInt32LE(0x02014b50,0); c.writeUInt16LE(20,4); c.writeUInt16LE(20,6); c.writeUInt16LE(0x0800,8); c.writeUInt16LE(0,10); c.writeUInt16LE(0,12); c.writeUInt16LE(0x21,14);
    c.writeUInt32LE(crc,16); c.writeUInt32LE(data.length,20); c.writeUInt32LE(data.length,24); c.writeUInt16LE(nb.length,28); c.writeUInt16LE(0,30); c.writeUInt16LE(0,32); c.writeUInt16LE(0,34); c.writeUInt16LE(0,36); c.writeUInt32LE(0,38); c.writeUInt32LE(offset,42); nb.copy(c,46);
    centrals.push(c); offset += l.length + data.length;
  }
  const local=Buffer.concat(locals), central=Buffer.concat(centrals), end=Buffer.alloc(22);
  end.writeUInt32LE(0x06054b50,0); end.writeUInt16LE(0,4); end.writeUInt16LE(0,6); end.writeUInt16LE(Object.keys(files).length,8); end.writeUInt16LE(Object.keys(files).length,10); end.writeUInt32LE(central.length,12); end.writeUInt32LE(local.length,16); end.writeUInt16LE(0,20);
  return Buffer.concat([local,central,end]);
}
async function main() {
  const read = p => fs.readFile(path.join(root,p),'utf8');
  const lesson=await read(INPUT.lesson), assessment=await read(INPUT.assessment), cards=JSON.parse(await read(INPUT.cards));
  const bodyLesson=render(lesson), bodyAssessment=render(assessment);
  const cardBody='<div class="status"><strong>使用说明</strong>先独立回忆或作答，再按提示回看教材。自检卡不提供标准答案。</div>' + cards.cards.map((c,i)=>'<section class="card"><h2>自检卡 '+(i+1)+'</h2><p><strong>对应节点：</strong>'+esc(c.node_id)+'　<strong>建议用时：</strong>'+esc(c.estimated_minutes)+'分钟</p><p><strong>任务：</strong>'+inline(c.front)+'</p><div class="hint"><strong>提示：</strong>'+inline(c.hint)+'</div><p><strong>完成后自查：</strong>'+inline(c.feedback_strategy)+'</p><p><a href="教材.html#node-'+esc(c.node_id)+'">回看相关教材段落</a></p></section>').join('');
  const indexBody='<div class="status"><strong>G7构建候选版</strong>G6-content-pass；项目负责人已批准进入G7。当前仅供Private内部预览，尚未发行，不得公开再分发。</div><section class="card"><h2>1. 阅读教材</h2><a href="教材.html">打开教材HTML</a></section><section class="card"><h2>2. 完成单元综合验收</h2><a href="课后练习.html">打开课后练习HTML</a></section><section class="card"><h2>3. 使用自检卡</h2><a href="self-check.html">打开自检卡</a></section>';
  await fs.mkdir(path.join(out,'assets'),{recursive:true}); await fs.mkdir(path.join(out,'data'),{recursive:true});
  const outputs={
    'index.html':page('01-G 学习包','知识整合与综合验收｜G7候选版',indexBody),
    '教材.html':page('01-G 知识整合与综合验收','从企业融资到证券流通｜学生阅读版',bodyLesson),
    '课后练习.html':page('01-G 单元综合验收','Q01结构图 · Q02融资分析 · Q03独立综合测评',bodyAssessment),
    'self-check.html':page('01-G 学生自检卡','六张自检卡 · 不含答案或评分密钥',cardBody)
  };
  for (const [n,c] of Object.entries(outputs)) await fs.writeFile(path.join(out,n),c,'utf8');
  const copyMap={
    [INPUT.svg1]:'assets/01-G-financing-relations.svg',[INPUT.svg2]:'assets/01-G-market-roles.svg',
    [INPUT.nodes]:'data/nodes-01.csv',[INPUT.edges]:'data/edges-01.csv',[INPUT.lessonMap]:'data/lesson-map-01.csv'
  };
  for (const [src,dst] of Object.entries(copyMap)) await fs.copyFile(path.join(root,src),path.join(out,dst));
  const pdfManifestPath=path.join(out,'pdf','pdf-build-manifest.json');
  let pdfManifest=null;
  try { pdfManifest=JSON.parse(await fs.readFile(pdfManifestPath,'utf8')); } catch {}
  const readme='01-G 离线学习包（G7候选版）\n\n包含4个HTML页面、2张SVG、3份图谱CSV快照、manifest和本说明。解压后打开 index.html。\n本包为Private学生学习候选材料，尚未授权公开再分发。\n'+(pdfManifest?'另含4份PDF，位于 pdf/ 目录。\n':'PDF尚未构建。\n')+'不包含教师答案、评分rubric、关键错误字典或教师回归作答。\n';
  await fs.writeFile(path.join(out,'README.md'),readme,'utf8');
  const inputShas={}; for (const p of Object.values(INPUT)) inputShas[p]=gitBlobSha(await fs.readFile(path.join(root,p)));
  const pdfOutputs=pdfManifest ? pdfManifest.outputs : [];
  const manifest={outputs:{},lesson_id:'01-G',build_stage:'G7 candidate',build_date:buildDate,release_status:'candidate-not-released',g7_validation_status:'validated-awaiting-owner-approval',g7_validation_date:'2026-11-16',owner_final_approval:false,public_redistribution_authorized:false,repository_visibility:'Private',g6:{status:'G6-content-pass',score:90,critical:0,major:0,minor:1,review:'reviews/01-G-g6-targeted-rereview-20261101.md'},editor_approval:'approved',source_cutoff_date:'2026-10-30',inputs:inputShas,pdf_status:pdfManifest?'built':'not-built',pdf_outputs:pdfOutputs,offline_zip_status:'built',copyright_status:'Private archive only; no public redistribution authorization',ci_status:'CI-not-executed'};
  for (const [n,c] of Object.entries(outputs)) manifest.outputs[n]=gitBlobSha(Buffer.from(c,'utf8'));
  await fs.writeFile(path.join(out,'manifest.json'),JSON.stringify(manifest,null,2)+'\n','utf8');
  const packageFiles=['index.html','教材.html','课后练习.html','self-check.html','README.md','manifest.json','assets/01-G-financing-relations.svg','assets/01-G-market-roles.svg','data/nodes-01.csv','data/edges-01.csv','data/lesson-map-01.csv'];
  if (pdfManifest) packageFiles.push('pdf/01-G-教材.pdf','pdf/01-G-课后练习.pdf','pdf/01-G-自检卡.pdf','pdf/01-G-完整学习材料.pdf','pdf/pdf-build-manifest.json');
  const zipFiles={}; for (const relative of packageFiles) zipFiles[relative]=await fs.readFile(path.join(out,relative));
  await fs.writeFile(path.join(out,'01-G-网页学习包.zip'),zipStore(zipFiles));
  console.log(JSON.stringify({out,htmlPages:Object.keys(outputs).length,cardCount:cards.cards.length,zipEntries:Object.keys(zipFiles).length}));
}
main().catch(e=>{console.error(e);process.exit(1);});
