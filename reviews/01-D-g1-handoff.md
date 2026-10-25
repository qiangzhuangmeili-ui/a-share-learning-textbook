# 01-D G1→G2交接记录

- **课号/节点**：01-D；`K-01-D-01`、`K-01-D-02`、`K-01-D-03`。
- **主任务/主PR**：[Issue #66](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/66) / [Draft PR #67](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/67)。
- **工作分支**：`lesson/01-D`。
- **当前阶段**：G0总编辑范围签收完成；G1来源卡与来源索引已提交；G2未开始。
- **已读项目规范**：`docs/PROJECT_WORKFLOW.md` V0.5、`docs/SOURCE_POLICY.md` V0.1、`docs/HANDOFF_PROTOCOL.md`、`prompts/roles/01_SOURCE_RESEARCHER.md`。
- **新增来源卡**：`sources/cards/01-D/README.md`及15张新增source_id卡片；另对3条既有深交所种子来源建卡并更新访问状态；`sources/sources.csv`新增15条记录。
- **原始来源范围**：中国证监会、国家市场监督管理总局托管的法律全文、司法部国家行政法规库、上交所ETF教育/FAQ、美国SEC Investor.gov（只作外国法域的一般概念对照）。
- **实际核验**：已打开原始官方页面及选定条文/段落；具体范围见每张source card。没有完成完整法律沿革/所有产品合同/版权许可的穷尽核查。来源存在不代表claim已证实。
- **G2可做**：对分类轴、基金份额权利、ETF与底层敞口、存款保险范围、基金申赎和风险陈述建立逐条claim ledger；优先用中国法律/监管/交易所原始资料，明确法域和适用时间；对不支持的主张标记unsupported或needs-source。
- **G2不可做**：不得把草案作为现行法规；不得把ETF投教中的宣传式概括当成无条件事实；不得写学生正文、替学生解题、把教师rubric/答案放进学生仓库。
- **开放问题**：人民币现钞与存款教学分类；具体黄金ETF的合同/持仓；股票/债券ETF的实际流动性与风险边界；中国房产/实物资产的教学分类口径；2026征求意见稿最终状态；来源版权与再传播许可。
- **状态**：`G1-source-collection-draft-complete / G2-fact-check-pending / PR-draft-private-unmerged`。

## 2026-10-24后续状态更新（保留原始G1交接记录）
- G2已在同一主PR继续开展，不能再按本交接单原始时间点理解为“未开始”。新增 `sources/claim-ledgers/01-D.csv` 28条主张、`reviews/01-D-source-review.md`逐条核验报告及 `reviews/01-D-g2-handoff.md`。
- G2台账完成结构检查：28个唯一claim_id、每行9列；来源索引27条、source_id唯一、每行11列；所有claim引用的source_id均存在。
- 事实核验报告由当前执行会话中的AI形成，**不是独立第二审稿人签署**；总编辑/独立复核签收仍待办。PR保持Draft、仓库保持Private。


## 2026-10-24补证后续状态（保留原始G1记录）
- G2初审收到复审者的覆盖不完整意见后，已新增7张来源卡并补入CL-01-D-029至CL-01-D-035；详细证据与精确定位见`reviews/01-D-g2-supplement-01.md`。
- `sources/cards/01-D/README.md`已按实际卡片路径修正为25张来源卡，其中23张已打开并阅读所列定位，`SRC-SZSE-05`和`SRC-SZSE-03`仍为unverified。
- 当前G2状态为`G2-returned-for-evidence-coverage / targeted-review-pending`；新增映射待复核，不得将G2写成通过。
