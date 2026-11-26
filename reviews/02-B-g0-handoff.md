# 02-B G0交接单｜2026-11-26

- 对话角色/本次任务：00项目总编辑与调度｜02-B G0范围冻结、自检与双队列分离
- 日期/课号/节点ID：2026-11-26｜02-B｜K-02-B-01/02/03（候选，等待负责人签收）
- 仓库/分支/关联Issue或PR：`qiangzhuangmeili-ui/a-share-learning-textbook`｜`lesson/02-B`｜Issue #81｜PR #82（Open/Draft）
- 历史审稿分流：Issue #80；本Issue不承接历史PR合并或发布。
- 已读取的关键文件与SHA：详见`reviews/02-B-g0-check.md`第1节。
- 本轮实际创建/修改文件：
  - `blueprints/02-B-g0.md`：G0范围、三个候选目标、60分钟预算、先修、课程边界、G1/G2研究方向。
  - `curriculum/nodes-02.csv`：追加三个02-B候选节点；source_ids留空，状态planned。
  - `reviews/02-B-g0-check.md`：记录基线、对齐、边界、风险和G0自检结论。
  - `reviews/02-B-g0-handoff.md`：本交接单。
- 已证实的课程设计输入：PR #71的02-B行明确60分钟、权利类别/股东会与表决权/权利适用条件、股东权利辨析表；PR #71本身仍Open/Draft，但已有2026-11-18负责人架构签收记录。
- 风格输入：已读取01-A学生教材、01-F学生教材HTML和02-A正文；本轮只把风格要求写入编辑蓝图，不复制或改写旧教材正文。
- 未核问题/阻断：
  1. G0候选节点与题号尚待负责人签收。
  2. 股东权利清单、表决规则、信息权利条件、股东义务及权利滥用边界均未完成G1/G2法律核验。
  3. PR #71仍Draft且分支落后main；本轮不合并该PR，也不依赖其旧分支作为新工作分支基线。
- 校验：节点表保留02-A既有三行并追加02-B三行；三个新ID和题号唯一；每节点15分钟；source_ids为空；状态planned。G0不修改edges-02.csv，图谱边留待G3。现有`scripts/validate_curriculum.py`仅验证unit-01，不把它误报为unit-02验证。
- 任务门禁：总编辑自检完成；**G0待负责人签收，G1未启动**。
- 下一角色及仅允许任务：
  - 首先由课程负责人签收或要求修改G0候选范围。
  - 签收后交`prompts/roles/01_SOURCE_RESEARCHER.md`执行G1：只采集中国现行官方/权威来源、来源卡和sources.csv增量；不写学生教材、不创建答案、不更改已签收节点ID。
  - G2须逐条核验claim→source→原文定位→适用范围/时效；未核实法律结论不得进入G4正文。
- 操作限制：仓库保持Private；不合并PR、不公开、不创建Release；教师答案、评分密钥及真实学员数据不得进入学生仓库。


## 2026-11-26状态更新

课程负责人已批准G0范围，签收记录见`reviews/02-B-g0-signoff-20261126.md`。G1来源研究已完成并交接，见`sources/02-B-g1.md`、`reviews/02-B-g1-check.md`和`reviews/02-B-g1-handoff.md`。原G0交接中“待签收”仅表示签收前的历史状态；当前G0已PASS，G1已PASS with explicit exclusions，G2尚未开始。
