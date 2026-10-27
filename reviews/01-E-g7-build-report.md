# 01-E G7静态构建与发行前验收报告

- 日期：2026-10-27
- 课程：01-E《金融市场参与者及职能》
- 关联：Issue #68；PR #69；分支 `lesson/01-E`
- 阶段：G7进行中；**工程预览候选，未正式发行**。
- G6：独立AI定向复审已记录 `G6-content-pass`；全文90/100，Critical=0、Major=0。项目负责人已批准进入G7，不代表正式发行授权。
- 冻结学生源文件Git blob SHA：
  - 教材 `f98aa13643f900dfed93d855352048b5af628745`
  - 正式题面 `6d0f00c285218518474fcffee0dbd3b070ceee4c`
  - 原始卡片JSON（源候选） `bd2180c3ec42c03519b12da4bc40a9f68865e013`
  - SVG `8c0e62efd954051e00fc07aa53df28aa5e04b22b`
  - nodes CSV `e5236f1e3109d5d18bcb28747fbec0f86ed34637`
  - edges CSV `5a982c5e13e1175ca34c30e847de2ccb8ac76deb`

## 实际构建产物

- `finished-lessons/01-E/index.html` — Git blob `4eb0bc2472b755a3a7b3ecf5d208b254ea01946c`
- `finished-lessons/01-E/assessment.html` — Git blob `4ba9a88dc9a1887b8532abf31258c4434f721e1c`
- `finished-lessons/01-E/self-check.html` — Git blob `b0b0a799921636620d80a3e9a0b14d6be57659c0`
- `finished-lessons/01-E/01-E-完整学习材料.pdf` — Git blob `4045e43d0a5e23cc4c15c2a27290ff67a4fc6905`，生成器计7页。PDF保留图示文字替代，完整SVG随HTML/ZIP提供。
- `finished-lessons/01-E/01-E-网页学习包.zip` — Git blob `0314fe8ee16d6743f8e5fcd392d10e1dbe467c30`，含9个离线文件（3个HTML、PDF、README、manifest、SVG、清洁卡片JSON、图谱JSON）。
- `finished-lessons/01-E/cards/unit-01/01-E.json` — Git blob `762c3ed40ee50ecdc4969abdd91d91a362925544`。
- `finished-lessons/01-E/curriculum/01-E-graph.json` — Git blob `b59585a2e355249f3d42f627df49488c32c4a539`。
- `finished-lessons/01-E/manifest.json` — Git blob `489a4f085b9808f7cc1577f700f8d59709321c61`。

题号对齐核查基于正式练习Markdown的内部`assessment_id`注释与卡片JSON的`assessment_id`字段。HTML构建时按设计移除这些HTML注释，因此不应要求学生页面显示内部题号。

## 已执行检查

|检查项|结果|证据/说明|
|---|---|---|
|HTML静态页面|通过|生成index、assessment、self-check三个页面，均带`noindex,nofollow`|
|稳定节点锚点|通过|K-01-E-01、K-01-E-02、K-01-E-03均存在于教材HTML|
|本地导航与图示路径|通过|三个页面互相链接；教材图示路径指向本地SVG|
|正式题号与自检卡映射|通过|源Markdown中的assessment_id注释与三张卡的assessment_id逐一匹配；这些内部ID注释按设计不显示在学生HTML中|
|图谱结构|通过|21节点、37边；所有边端点可解析。此项为本轮工具内结构检查，不是CI结果|
|答案隔离|通过|学生包卡片`answer_ref=null`；未发现`private-key/01-E/`、`KE-01-E-`或回归评分字段泄漏|
|PDF构建|已生成|7页；PDF对象/xref结构由生成器构造；**视觉抽查仍待完成**|
|离线ZIP|结构校验通过|9个文件条目；已核对每个本地文件头、文件名、大小、CRC32、中央目录偏移和EOCD，全部通过。仍建议使用标准解压工具做一次独立抽查|
|官方外链|部分确认|8个唯一URL中7个在线获取成功；上交所介绍页返回cache miss，不能据此断言损坏|
|GitHub Actions|无成功证据|run `40439911346` 的结论为failure，job没有记录steps；不宣称CI成功|
|正式发行/公开访问|未执行|未合并、未更改Private可见性、未部署，未标记`G7-released`|

## 外链复核

- 可在线获取：国家市场监督管理总局《证券法》、证监会《证券登记结算管理办法》、证监会《客户交易结算资金管理办法》、国家市场监督管理总局《证券投资基金法》、证监会机构介绍、证监会证券市场主体投教页、中国结算公司概况。
- 待确认：上海证券交易所“交易所介绍”链接 `https://www.sse.com.cn/aboutus/sseintroduction/introduction/`。本次抓取返回cache miss；这是检查工具未取得页面内容，不是已确认404。

## 发布前剩余事项

1. 人工打开PDF做页面布局、换行、表格与中文字形抽查；若发现缺字/分页问题，先修正PDF生成器再重建。
2. 确认上交所介绍链接；如持续不可用，查找并核实同站官方替代URL，再经内容编辑批准后更新源文件/预览。
3. 使用标准解压工具独立解压ZIP，并打开三个HTML页面，确认图片、导航和PDF在离线环境下可用；本轮已通过结构与CRC32检查，但尚未用独立解压器实测。
4. 若Actions runner仍不可用，保留`CI-not-executed`证据；由负责人确认是否接受有日志的等效本地构建流程。不能把当前job failure写成CI通过。
5. 正式发行前由负责人另行明确授权；本轮“进入G7”不自动授权合并或发布。

## 发行安全

- 仓库保持Private；PR #69保持Open/Draft/未合并。
- 不包含教师答案、评分合同、私有回归案例或真实学员数据。
- 未宣称完成真人学员试学、手机/读屏器实测、全量外链核验或公开部署。


## PDF排版修复｜v0.1.1-g7-layout-revision-2026-10-27（2026-10-27）

- 反馈确认：上一版7页PDF未遵循01-A旧版教材的视觉规范，缺少封面、标准页眉页脚、合理留白和完整图示，属于构建质量问题。
- 修复：以 `finished-lessons/01-A/01-A-完整学习材料.pdf` 的A4版式作为基线，恢复封面、深蓝页眉、页脚/页码、章节标题强调色、正文行距、浅色表头与表格边框，并将参与者关系图以矢量示意形式嵌入PDF。
- 新PDF：13页；A4 MediaBox为`595.28 × 841.89 pt`；保留教材与正式练习源Markdown原文，未改写课程内容。
- PDF Git blob：`c511919acaefb60821e88fe95389cab01ac0c0e4`；ZIP Git blob：`ce218974fae9f8171a4e84f1a857ec3e2f36fc66`（13个文件条目）。
- 已执行程序检查：PDF页对象、xref、字体映射、页码、页眉页脚及正文内容边界；ZIP本地文件头与CRC32检查通过。
- 限制：尚未在实际PDF阅读器中逐页查看渲染截图，因此程序结构检查不等同于最终视觉验收；G7仍未关闭，发行仍未授权。


### 排版微调记录
- 术语表单独采用略紧凑的字号与单元格内边距，避免延伸阅读末尾两条参考来源单独落到一页。
- 修订后的PDF为13页；最终版SHA：`c511919acaefb60821e88fe95389cab01ac0c0e4`；ZIP SHA：`ce218974fae9f8171a4e84f1a857ec3e2f36fc66`。


## HTML阅读版排版统一｜v0.1.2-html-layout-2026-10-27（2026-10-27）

- 用户澄清所需交付物为美观、经过排版的HTML网页教材，而非PDF。
- 已以 `finished-lessons/01-A/index.html` 的实际CSS为基线，统一01-E教材、正式练习、自检卡的深蓝固定导航、居中白色阅读页面、标题层级、正文行距、引用区、表格、页脚和移动端布局。
- 关系图容器可在窄屏横向滚动；三个HTML页面导航一致并标示当前页面。
- 本次只改HTML样式、导航和页面元信息；教材、练习与自检卡主体教学内容保持不变。
- 主体内容差异检查：`{"lesson":true,"assessment":true,"selfCheck":true}`。
- ZIP学习包同步更新，供离线浏览器打开；私有预览、未发行状态保持不变。
