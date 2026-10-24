# 01-C｜G7发布工程与安全首轮预检（2026-10-23）

> **此文是G7实际启动后的首轮静态/法律与工程现状核对，不是正式HTML/PDF构建成功、全量安全审计或`G7-released`的声明**。本轮只在既有Draft PR #65的Private工作分支编写审查证据；不合并main、不改仓库Public、不做GitHub Release/Tag、不导出未经安全验收的公共教材包。

## 1. G6通过与负责人批准的准确继承

- `reviews/01-C-g6-independent-review.md`独立首轮原始结论88/100、Critical0/Major1/Minor4，作为历史保留；
- `reviews/01-C-g6-targeted-review-record.md`归档了项目方提供的独立定向复核摘要：**92/100、Critical0/Major0/Minor4**。**92分评审底稿、分项与独立签署凭据在此前没有成功附仓库**，G6归档诚实注明来源，不虚构；
- 用户在本次对话明确答复“同意”，项目负责人内容采纳文件已实际提交`reviews/01-C-editor-approval.md`，commit `79358cba71e7196e352f602de05b8a40451c78ba`，因此`editor-approved`已成立且**仅授权G7核验，不等于发布授权**；
- 学生教材课程主体内容仍以`939506bf06801eb2260bdf7e2ba715bfc9cfe01d`为候选提交：正文、三道正式题与初始冻结一致，仅自检卡两项根级教师资源存在状态变更。后续G7证据与工作队列commit不重新写入考试答案。

## 2. 本轮真实执行的学生内容静态核对

通过GitHub Private仓库连接器远端读取八份源文件并在JavaScript环境直接解析；这**不是**`scripts/validate_curriculum.py`或GitHub Actions实际运行：

|对象|可验证结果|仍未发生的验证|
|---|---|---|
|知识网络|21节点、35条有类型边，其中30条`requires`；拓扑遍历无先修环；课程`K-01-C-01/02/03`与Q题号一一对应|没有执行GitHub Actions的Python job；不能称CI通过|
|课程锚点|教材中3个`node-K-01-C-`锚点各一次；独立正式题3个`Q-01-C-`锚点各一次|尚未在正式产出的HTML页面中实际点击锚点|
|源码内部超链接|教材与试题Markdown相对路径及锚点**共9项**目标可在同一分支找到，未检测到丢失文件；6张卡片的教材和试题锚点也与节点表一致|未构建或抓取导出后HTML页面，也未做实际离线URL浏览|
|图示|三张`figures/unit-01/01-C-*.svg`存在，分别有`title`、`desc`、`role=img`，在本轮浅层静态源文件扫描未见script/foreignObject/图片远端依赖。教材Markdown均有alt和图下纯文字说明|没有浏览器渲染、屏幕阅读器或实际HTML/PDF嵌图视觉检查|
|学习资料|学生正文、独立正式题、六卡及三图均保持原候选内容，三题/六卡无教师答案直链；`teacher_key_location=null`、六卡`answer_ref=null`、`rubric_ref=null`、`mastery_auto_award=false`|未完整扫描原Git所有refs、历史提交、PR附件、分支备份/其他用户可见入口|
|法律原始链接|正文4项政府法源页面本轮通过网页打开：中国商务部转载2023公司法、中国审计署转载2006破产法、证监会2023第222号令公告、北京市政府转载2019证券法|证监会PDF附件条文未在**本轮**重新逐页阅读；外部链接未来可能变动|
|学生版权/素材|图示按G4记录为本项目原创SVG，正文为原创讲解，官方法条以名称/链接引用而非复制整篇|缺未来发行副本的自动化素材许可清单与代码/许可审计签发|

**静态检查中的一次假阳性及修正**：第一次解析node CSV中的`lesson_anchor`字段时错误地把完整`lessons/unit-01/01-C.md#node-...`路径当锚点名称，误报3个缺失；将其按`#`拆出真正HTML锚点ID后重新远端验证3/3及对应正式题3/3均唯一、通过。不能把第一次误报写成教材缺陷。

## 3. 截至本轮检索时的法律时效观察（不可冒称穷尽）

1. 2023《中华人民共和国公司法》商务部转载国家法规库页面标“**现行有效**”、实施2024-07-01：<https://policy.mofcom.gov.cn/claw/clawContent.shtml?id=98771>。
2. 2006《中华人民共和国企业破产法》审计署转载文本可读：<https://www.audit.gov.cn/n7/n34/n58/c109660/content.html>；2026-08-25新华社报道该法**修订草案二审**，并非已生效新法：<https://www.xinhuanet.com/20260825/9c02cdacfa2947ddad0d19e46b596fd3/c.html>；2026-09-30上海发改委转载讨论仍将其称为二审稿：<https://fgw.sh.gov.cn/ys-mtbdao/20260930/11d61b5b57c14971ac18919bea20181f.html>。本轮没有查到足以证实截至2026-10-23修订法已经公布生效的官方文本，**不等于保证2026-10-23所有新文件检索穷尽**。正式G7发布当日须再访问全国人大/官方现行法律数据库定向复核第109、110、113、132条及变动后的清偿规则。
3. 证监会第222号令官方公告及PDF入口仍可打开：<https://www.csrc.gov.cn/csrc/c101953/c7438204/content.shtml>（2023-10-20施行）；本轮没有找到可取代这一旧公告的生效新办法原文，不作穷尽保证。
4. 2019证券法北京市政府转载网页显示“有效性是”并列2020-03-01施行：<https://www.beijing.gov.cn/zhengce/zhengcefagui/qtwj/202111/t20211124_2544351.html>。

**法律关卡结论仅为初步观察，不是截至真实发行日的`source-currentness-FINAL-PASS`。**

## 4. 真实GitHub Actions工程状态（不可误报）

- 仓库现有工作流`.github/workflows/validate-curriculum.yml`可读取，步骤设计为checkout → Python3.11 → 运行`scripts/validate_curriculum.py`。
- 本轮通过GitHub REST读取最近的课程PR runs，最近一次run ID **39939790750**（2026-10-23T10:32:08Z，事件`pull_request`）为`completed/failure`；深入读取job `structure`后确认**runner_name为空、steps=[]、job=failure**。因此**没有Python验证脚本实际运行的证据**，既不声称数据CI通过，也不能把这个failure直接归因于教材CSV。需要仓库工程/Actions管理人排查runner供给、工作流批准权限和账单/配额等可能原因，不能在未排查前指定唯一原因。
- 已以GitHub连接器取原数据运行了**独立JavaScript结构检查**，算作可追溯的静态替代预检，不冒充`python scripts/validate_curriculum.py`、Actions正式测试或具日志的G7完整发布构建。
- 工作流触发的最新run可能继续改变，应在最终候选commit上重新查询最新run及步骤再定工程结论。

## 5. 当前G7明确阻断与待做

- **尚未生成/打开01-C正式HTML与PDF发行候选**，没有可复现渲染日志、文件SHA256、离线图片/链接实测、静态清单、Changelog版本条目与全套学生文件出口快照。按照`prompts/roles/08_RELEASE_ENGINEER.md`不能声称已生成学习包或`G7-released`。
- **历史安全硬门禁**：原教材Private Git仓库历史包括01-A教师资料历史和01-C早期审查正式题部分验算；已经在当前树删除不意味着旧Git提交消失。**绝不可直接将现仓库或其Git refs/PR历史设为Public**；任何学生发布副本只能从经核对的白名单文件复制到**全新安全历史**，并在发行前执行检索和人工审计。
- 已有的独立Private教师仓库只完成了存在性/Private标志的查验；所有协作者、App访问、分支备份、部署凭证与公开镜像尚未完成专项审核；不能用私有标志替代全部访问策略验证。
- **Minor四项**依独立G6报告保留非阻断；必要时仅对实改文字/图的diff核实，不重开全面G6。学习效果试测/真机/实际读屏器属于未来触发的独立专项，不因目前没做而扣G6分。
- 没有GitHub tag/Release，没有合并到main或把PR改为非Draft；发布的最终授权需要用户在看完以上G7实证报告后另行确认。

## 6. G7当前可准确登记的状态

`editor-approved`——**已获得用户批准并提交记录**。

`G7-static-structure-preflight`——**PASS（仅原文件结构和链接定位）**。

`G7-law-currentness-preliminary`——**官方现有链接可读，立法动态非穷尽**。

`G7-build-and-render`——**NOT EXECUTED**。

`G7-CI-run`——**failure-with-zero-steps，非脚本断言失败**。

`G7-history-security-and-publication`——**BLOCKED，禁止公开原仓库**。

`G7-released`——**NO**。
