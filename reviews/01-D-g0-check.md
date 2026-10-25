# 01-D｜G0范围、先修图与编辑自检记录

**日期**：2026-10-24 ｜ **Issue**：#66 ｜ **阶段**：G0自检，**不是G6独立审稿** ｜ **角色**：`prompts/roles/00_COORDINATOR.md`

## 证据基线（均从GitHub实读）
- 仓库 `qiangzhuangmeili-ui/a-share-learning-textbook`：Private；默认分支 `main`，G0从 `b7c697161194cf9a53a51a8dd85bcabe661c8781` 创建 `lesson/01-D`。
- `PROJECT_PLAN.md` V0.3、`docs/PROJECT_WORKFLOW.md` V0.5、`docs/CONTENT_STANDARD.md` V0.6、`docs/SOURCE_POLICY.md`、`docs/HANDOFF_PROTOCOL.md`、`prompts/roles/00_COORDINATOR.md`。
- `curriculum/nodes-01.csv` blob `a529622920c82971872905db3591945a0f60b684`；`curriculum/edges-01.csv` blob `6fdaab5bf4bffa77b0e42ed8049464a8a75f5832`；`curriculum/lesson-map-01.csv`及 `sources/sources.csv`。
- 已对照 `finished-lessons/01-A/教材.md`、`finished-lessons/01-B/教材.md` 的开篇与解释语体；01-C最新状态据PR #65和其G7归档信息，私有授权学生版 `01-C/v1.0.0` 已于10月24日发行但原源码PR仍Draft。

## 实际执行的结构预检（GitHub读取后在当前工具会话JS计算；非CI）
|检查|结果|
|---|---|
|课程图谱节点|21；21个node ID唯一|
|图谱关系边|35：30 requires，2 related_to，2 contrasts_with，1 applies_to|
|悬空边端点|0|
|requires有向拓扑扫描|21/21节点遍历，**未发现环**|
|01-D预置节点|K-01-D-01、K-01-D-02、K-01-D-03，共3个|
|既定考试映射|Q-01-D-01、Q-01-D-02、Q-01-D-03，一一对应|
|每节点预计学时与单课总时长|15分钟 ×3个节点；lesson-map单课60分钟|
|原始种子来源|main sources.csv 共12条，source ID唯一12；01-D沿用SRC-SEC-01、SRC-SEC-02，但均是美国投教种子，不能直接当中国现行法证据|
|原始图谱写入|G0未改 `curriculum/nodes-01.csv` / `edges-01.csv`；G3再决定是否更新source_ids与边|

**检查方式限制**：上述是读取CSV后在内存解析与Kahn拓扑扫描的结构性JS结果；没有执行GitHub Actions、仓库Python测试或G6事实/教学审稿，不能宣称CI=success。G0尚未产生教材中的真实锚点，不能说课程HTML锚点已验收。

## 审稿问题及分级（阶段风险，不是G6评分）
- **重大预防项**：多轴分类必须表达准确（ETF份额本身为金融工具，不等于底层股票/债券/黄金实物）；分类标准有交叉，单层互斥树会误导初学者。
- **重大预防项**：货币市场基金与银行存款、本金风险、实际流动性不得写成等同或绝对；法规须分中国/美国适用边界。
- **时效观察**：证监会2026-10-09公开征求意见的基金运作管理办法修订稿尚非本轮确认的生效规则；G2及G7必须复核最新公告。
- **教学负荷**：不得在60分钟将ETF交易机制、衍生品、不动产法、税收或产品选购策略加入必答范围；期限和风险承受能力可作为比较背景但不变成投资建议。
- **保密**：教师完整rubric不得进入本Git历史；01-A和01-C既往污染历史的公开风险仍需留独立审稿队列。

## 自检结论与放行边界
**已完成**：三稳定节点和题号、60分钟结构、分类树学习作品、必须规避的概念错误、官方资料初探、历史工作分线。**未完成**：G0独立编辑签收、G1正式采集、G2逐条核验、G3对齐、G4学生正文与原创配图、G5题卡/教师隔离、G6独立评分、G7构建发行。

状态建议：`G0-artifacts-committed / editor-review-pending`（在GitHub实际提交完成后才使用前半句）；**不得**因总编辑自检就勾选G6或宣布G7。

## PR建成后的远端与Actions核查（2026-10-24追加）
- [Draft PR #67](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/67) 实际为 `open/draft/unmerged`，base=`main`、head=`lesson/01-D`；GitHub返回仅5个变更路径：本G0蓝图、来源候选、审核、交接及双队列，没有学生题答案或教师评分资料。
- GitHub Actions与当时PR head关联的run **40075617658**：`completed/failure`。其 `structure` job ID **120818192772** 返回 `completed/failure`，**没有返回可用的步骤列表**（`steps=null`），也没有提供runner名称。这与执行并未证实的历史问题相似，但未核实本次失败根因；不能认定Python脚本或课程图谱断言失败，**也不能宣称CI成功**。
- 真实且仅适用于G0的结构结果仍是本报告上述GitHub CSV→内存JS核查；项目CI标记 `CI-not-verified / Actions-failed-without-step-evidence`。后续G1/G3/G7如需等效验证，须有可复现脚本执行、退出码、日志与产物，或修复runner后重跑。


## G1阶段末次远端结构核查（2026-10-24）
- 最新PR head关联Actions run **40084257049**：`completed/failure`；job `structure` ID **120843830462** 无可用步骤列表（`steps=null`）。失败原因未证实；不可写CI通过，也不能据此判断资料卡内容失败。
- 远端回读 `sources/sources.csv`：24条数据记录，source_id全部唯一，数据行列数11；G1新增12条与既有12条共24条。来源卡目录有12张卡片及索引README。
- PR远端变更路径数：22；最新head：`40f0224b54d7b082aceffb4b7e02502fa7ba5a6e`。以上是GitHub内容/结构读取与手工JS检查，不等同于CI运行成功、G2事实核验或独立内容审稿。
